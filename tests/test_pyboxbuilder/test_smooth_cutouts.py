# SPDX-License-Identifier: Apache-2.0
"""Tests enforcing FR-108: smooth curved finger cutouts and spherical scoops by default."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

from pyboxbuilder import BoxType, CompartmentElement, ElementShape, FingerCut, Project, finger_bite
from pyboxbuilder.compartments.element import (
    build_element,
    effective_bottom_rounding,
    is_finger_bite_element,
)

REPO_ROOT = Path(__file__).resolve().parents[2]


class SmoothFingerCutoutTests(unittest.TestCase):
    """Verify FR-108 auto-smoothing, finger_bite() helper, and repo-wide box invariant."""

    def test_circular_finger_bite_auto_rounds_bottom(self) -> None:
        el = CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(12.0, 12.0),
            offset=(0.0, 0.0),
            depth=6.0,
            pull_out=False,
            label="TokenBite_0",
        )
        self.assertTrue(is_finger_bite_element(el))
        r = effective_bottom_rounding(el, 6.0)
        self.assertGreater(r, 0.0)
        self.assertAlmostEqual(r, min(6.0 * 0.9, 6.0 * 0.45), places=4)

    def test_explicit_zero_bottom_rounding_stays_sharp(self) -> None:
        el = CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(12.0, 12.0),
            offset=(0.0, 0.0),
            depth=6.0,
            bottom_rounding=0.0,
            pull_out=False,
            label="TokenBite_Sharp",
        )
        self.assertEqual(effective_bottom_rounding(el, 6.0), 0.0)

    def test_regular_token_well_keeps_flat_seat(self) -> None:
        el = CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(6.0, 6.0),
            offset=(0.0, 0.0),
            depth=3.0,
            pull_out=False,
            label="Token_0_0",
        )
        self.assertFalse(is_finger_bite_element(el))
        self.assertEqual(effective_bottom_rounding(el, 3.0), 0.0)

    def test_finger_bite_helper_uses_sphere_for_shallow_and_rounded_cyl_for_deep(self) -> None:
        shallow = finger_bite((10.0, 10.0), diameter=11.0, depth=2.6, z_offset=10.4, label="TokenBite")
        self.assertIs(shallow.shape, ElementShape.SPHERE_SCOOP)
        self.assertEqual(shallow.offset, (4.5, 4.5))
        self.assertIsNotNone(build_element(shallow, default_depth=13.0))

        deep = finger_bite((20.0, 20.0), diameter=20.0, depth=13.0, z_offset=0.0, label="CardBite")
        self.assertIs(deep.shape, ElementShape.CIRCLE)
        self.assertGreater(effective_bottom_rounding(deep, 13.0), 4.0)
        self.assertIsNotNone(build_element(deep, default_depth=13.0))

    def test_all_box_inserts_satisfy_fr108_smooth_finger_bites(self) -> None:
        """Every finger-bite element across all 39 games must be spherical or smoothly rounded."""
        boxes_dir = REPO_ROOT / "boxes"
        sharp_violations: list[str] = []
        checked = 0
        for script in sorted(boxes_dir.glob("*/*.py")):
            if script.stem != script.parent.name:
                continue
            spec = importlib.util.spec_from_file_location(f"fr108_{script.stem}", script)
            assert spec is not None and spec.loader is not None
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            proj = mod.project
            for box in proj.boxes:
                for comp in box.compartments:
                    for el in comp.elements:
                        if not is_finger_bite_element(el):
                            continue
                        checked += 1
                        if el.shape is ElementShape.SPHERE_SCOOP:
                            continue
                        if el.shape is ElementShape.CIRCLE:
                            d = el.depth if el.depth is not None else 5.0
                            if effective_bottom_rounding(el, d) <= 0.0:
                                sharp_violations.append(f"{script.stem}/{box.label}/{el.label}")

        self.assertGreater(checked, 100)
        self.assertEqual(
            sharp_violations,
            [],
            f"Found unrounded sharp cylindrical finger bites violating FR-108: {sharp_violations[:10]}",
        )

    def test_cap_and_slipover_money_boxes_honor_wall_only_scoops(self) -> None:
        """CapBox and SlipoverBox compartments with cut=FingerCut.SCOOP must carve wall dips, not floor holes."""
        import openscad

        def _mesh_vol(solid: object) -> float:
            raw = solid.to_csg().shape if hasattr(solid, "to_csg") else getattr(solid, "shape", solid)
            verts, faces = openscad.mesh(raw)
            vol = 0.0
            for f in faces:
                p0 = verts[f[0]]
                for k in range(1, len(f) - 1):
                    p1, p2 = verts[f[k]], verts[f[k + 1]]
                    vol += (
                        p0[0] * (p1[1] * p2[2] - p1[2] * p2[1])
                        + p0[1] * (p1[2] * p2[0] - p1[0] * p2[2])
                        + p0[2] * (p1[0] * p2[1] - p1[1] * p2[0])
                    ) / 6.0
            return abs(vol)

        for box_type in (BoxType.CAP, BoxType.SLIPOVER):
            vols: dict[bool, float] = {}
            for with_scoop in (False, True):
                proj = Project("MoneyTest", wall_thickness=2.0, floor_thickness=2.0, lid_thickness=2.0)
                b = proj.box(box_type, "MoneyBox", size=(120.0, 80.0, 14.0))
                for i in range(2):
                    b.compartment(
                        f"Denom_{i}",
                        width_ratio=0.5,
                        cut=FingerCut.SCOOP if with_scoop else None,
                    )
                body_piece = next(p for p in proj.build().pieces if p.kind == "body")
                vols[with_scoop] = _mesh_vol(body_piece._build())
            self.assertLess(
                vols[True],
                vols[False] - 50.0,
                f"{box_type.name} MoneyBox with cut=FingerCut.SCOOP must remove wall material for finger access",
            )

    def test_default_scoop_side_prefers_exterior_over_internal_divider(self) -> None:
        """Adjacent compartments never default to scooping through a shared internal divider."""
        from pyboxbuilder.box.interior import Interior
        from pyboxbuilder.compartments.carve import _divider_top_fillets, default_scoop_side
        from pyboxbuilder.compartments.layout import CompartmentPlacement
        from pyboxbuilder.enums import ScoopSide

        # Side-by-side share compartments (like 1835/SharesBox_1) with a ~2mm interior margin.
        interior = Interior(
            width=133.1,
            length=47.5,
            height=4.55,
            origin_x=2.45,
            origin_y=2.45,
            origin_z=2.0,
            wall_thickness=1.5,
        )
        left_p = CompartmentPlacement(
            label="Left",
            position=(4.48, 4.47),
            size=(63.5, 43.5),
            depth=4.55,
        )
        right_p = CompartmentPlacement(
            label="Right",
            position=(70.02, 4.47),
            size=(63.5, 43.5),
            depth=4.55,
        )
        placements = [left_p, right_p]

        self.assertEqual(default_scoop_side(left_p, interior, placements), ScoopSide.LEFT)
        self.assertEqual(default_scoop_side(right_p, interior, placements), ScoopSide.RIGHT)
        # Fallback without sibling placements still distinguishes left vs right via interior gaps.
        self.assertEqual(default_scoop_side(left_p, interior), ScoopSide.LEFT)
        self.assertEqual(default_scoop_side(right_p, interior), ScoopSide.RIGHT)

        # Divider fillets are emitted on both sides of the shared center divider (2 strips).
        fillets = _divider_top_fillets(placements, interior)
        self.assertEqual(len(fillets), 2)
        self.assertEqual(_divider_top_fillets([left_p], interior), [])

        # Three compartments in a row: middle compartment has neighbors on LEFT & RIGHT,
        # so it must choose an exterior FRONT wall rather than cutting either divider.
        mid_interior = Interior(
            width=195.0,
            length=45.0,
            height=10.0,
            origin_x=2.0,
            origin_y=2.0,
            origin_z=2.0,
            wall_thickness=2.0,
        )
        c0 = CompartmentPlacement(label="C0", position=(2.0, 2.0), size=(63.0, 45.0), depth=10.0)
        c1 = CompartmentPlacement(label="C1", position=(67.0, 2.0), size=(63.0, 45.0), depth=10.0)
        c2 = CompartmentPlacement(label="C2", position=(132.0, 2.0), size=(63.0, 45.0), depth=10.0)
        row = [c0, c1, c2]
        self.assertEqual(default_scoop_side(c0, mid_interior, row), ScoopSide.LEFT)
        self.assertEqual(default_scoop_side(c1, mid_interior, row), ScoopSide.FRONT)
        self.assertEqual(default_scoop_side(c2, mid_interior, row), ScoopSide.RIGHT)
        # 2 internal dividers => 4 fillet strips (2 per divider).
        self.assertEqual(len(_divider_top_fillets(row, mid_interior)), 4)
