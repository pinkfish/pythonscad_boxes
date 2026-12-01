# SPDX-License-Identifier: Apache-2.0
"""Tests enforcing FR-108: smooth curved finger cutouts and spherical scoops by default."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

from pyboxbuilder import CompartmentElement, ElementShape, finger_bite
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
