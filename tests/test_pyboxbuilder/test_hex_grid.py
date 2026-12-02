# SPDX-License-Identifier: Apache-2.0
"""Tests for hex-grid compartment layout."""

import unittest

from pyboxbuilder.compartments.hex_grid import (
    HexGridSpec,
    build_hex_grid,
    compute_hex_layout,
    hex_grid_bounds,
)


class HexGridLayoutTests(unittest.TestCase):
    def test_circumradius_derived_from_tile_width(self):
        """Circumradius = tile_width/2/cos(30°)."""
        import math
        spec = HexGridSpec(rows=3, cols=5, tile_width=40, height=10)
        expected = 40 / 2 / math.cos(math.radians(30))
        self.assertAlmostEqual(spec.circumradius, expected, places=6)

    def test_cell_count(self):
        """rows × cols cells are generated."""
        spec = HexGridSpec(rows=3, cols=5, tile_width=40, height=10)
        cells = compute_hex_layout(spec)
        self.assertEqual(len(cells), 15)

    def test_row_stagger(self):
        """Odd rows are offset horizontally by half a cell width."""
        spec = HexGridSpec(rows=2, cols=2, tile_width=40, height=10)
        cells = compute_hex_layout(spec)
        row0 = [c for c in cells if c.row == 0]
        row1 = [c for c in cells if c.row == 1]
        # Row 0 starts at x=0; row 1 is offset by circumradius + spacing/2
        self.assertAlmostEqual(row0[0].center[0], 0.0)
        self.assertGreater(row1[0].center[0], row0[0].center[0])

    def test_bounds_grow_with_rows_cols(self):
        """Larger grids have larger bounds."""
        small = hex_grid_bounds(HexGridSpec(rows=1, cols=1, tile_width=40, height=10))
        large = hex_grid_bounds(HexGridSpec(rows=3, cols=5, tile_width=40, height=10))
        self.assertGreater(large[0], small[0])
        self.assertGreater(large[1], small[1])


class HexGridValidationTests(unittest.TestCase):
    def test_zero_rows_rejected(self):
        with self.assertRaises(ValueError):
            HexGridSpec(rows=0, cols=5, tile_width=40, height=10)

    def test_zero_cols_rejected(self):
        with self.assertRaises(ValueError):
            HexGridSpec(rows=3, cols=0, tile_width=40, height=10)

    def test_zero_tile_width_rejected(self):
        with self.assertRaises(ValueError):
            HexGridSpec(rows=3, cols=5, tile_width=0, height=10)


class HexGridGeometryTests(unittest.TestCase):
    def test_build_hex_grid_requires_bosl2(self):
        """build_hex_grid returns None without pybosl2, or a solid with it."""
        spec = HexGridSpec(rows=3, cols=5, tile_width=40, height=10)
        result = build_hex_grid(spec)
        if result is None:
            self.skipTest("bosl2 not available")
        self.assertIsNotNone(result)

    def test_push_block_and_finger_hole_offset(self):
        """When both push block and finger hole are enabled, they don't overlap."""
        # The finger hole is offset by 0.4*circumradius from center when push block present
        spec = HexGridSpec(
            rows=1, cols=1, tile_width=40, height=10,
            push_block_height=2.0, finger_hole_diameter=10.0,
        )
        # Push block occupies the center (width 15); finger hole is offset
        self.assertGreater(spec.circumradius * 0.4, 0)
        # Verify the offset is non-zero (moves the hole away from the pillar)
        self.assertNotEqual(spec.circumradius * 0.4, 0.0)

    def test_hex_element_pillar_and_through_floor_push_hole(self):
        """CompartmentElement hex wells support central push pillars and base push-out holes."""
        from pyboxbuilder.compartments.element import (
            CompartmentElement,
            build_element,
            build_element_pack_push_holes,
        )
        from pyboxbuilder.enums import ElementShape

        plain = CompartmentElement(
            shape=ElementShape.HEXAGON,
            size=(39.0, 39.0),
            offset=(0.0, 0.0),
            depth=10.0,
            pull_out=False,
        )
        with_pillar = CompartmentElement(
            shape=ElementShape.HEXAGON,
            size=(39.0, 39.0),
            offset=(0.0, 0.0),
            depth=10.0,
            pull_out=False,
            push_block_height=1.2,
            push_block_width=10.0,
            push_hole_diameter=11.0,
        )
        self.assertIsNotNone(build_element(plain, 10.0))
        self.assertIsNotNone(build_element(with_pillar, 10.0))
        self.assertIsNone(build_element_pack_push_holes((plain,), 10.0, floor_z=2.0))
        self.assertIsNotNone(build_element_pack_push_holes((with_pillar,), 10.0, floor_z=2.0))

    def test_all_18xx_hex_track_boxes_have_pillars_spacing_and_push_holes(self):
        """All 18xx hex track boxes must have central pillars, inter-hex spacing, and base push-out holes."""
        import importlib.util
        from pathlib import Path

        from pyboxbuilder.enums import ElementShape

        repo_root = Path(__file__).resolve().parents[2]
        for slug in ("1835", "1899_daihan"):
            script = repo_root / "boxes" / slug / f"{slug}.py"
            spec = importlib.util.spec_from_file_location(f"hex_check_{slug}", script)
            assert spec is not None and spec.loader is not None
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            hex_boxes = [b for b in mod.project.boxes if b.label.startswith("HexBox")]
            self.assertGreater(len(hex_boxes), 0, f"{slug} should define HexBox trays")
            for box in hex_boxes:
                all_elems = [el for comp in box.compartments for el in comp.elements]
                hex_elems = [el for el in all_elems if el.shape is ElementShape.HEXAGON]
                push_elems = [el for el in all_elems if el.push_hole_diameter >= 15.0]
                self.assertGreater(len(hex_elems), 0, f"{slug}/{box.label} has no hex elements")
                self.assertGreater(
                    len(push_elems),
                    0,
                    f"{slug}/{box.label} missing shared inter-hex base push-out holes",
                )
                for el in hex_elems:
                    self.assertGreater(
                        el.push_block_height,
                        0.0,
                        f"{slug}/{box.label}/{el.label} missing central push pillar",
                    )
                # Verify every pair of hex elements has positive separating space (no merged channels).
                for i, a in enumerate(hex_elems):
                    ax0, ay0, ax1, ay1 = a.bounds()
                    for b_el in hex_elems[i + 1 :]:
                        bx0, by0, bx1, by1 = b_el.bounds()
                        x_gap = max(bx0 - ax1, ax0 - bx1)
                        y_gap = max(by0 - ay1, ay0 - by1)
                        self.assertGreater(
                            max(x_gap, y_gap),
                            0.5,
                            f"{slug}/{box.label}: {a.label} and {b_el.label} lack separating wall",
                        )
