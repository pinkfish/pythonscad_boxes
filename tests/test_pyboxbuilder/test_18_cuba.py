# SPDX-License-Identifier: Apache-2.0
"""Tests for the 18Cuba board game insert."""

import importlib.util
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[2] / "boxes" / "18_cuba" / "18_cuba.py"
_SPEC = importlib.util.spec_from_file_location("cuba_mod", _PATH)
cuba_mod = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(cuba_mod)

project = cuba_mod.project
box_width = cuba_mod.box_width
box_length = cuba_mod.box_length
box_height = cuba_mod.box_height


class Test18Cuba(unittest.TestCase):
    """Test suite for 18Cuba project build and layout."""

    def test_build_completes(self) -> None:
        """Verify the project builds all pieces without errors."""
        build = project.build()
        self.assertGreater(len(build.pieces), 5)

    def test_box_labels_present(self) -> None:
        """Verify all essential box labels are generated."""
        labels = {b.label for b in project._boxes}
        expected = {
            "MoneyBox_1",
            "MoneyBox_2",
            "TrainBox",
            "SharesBox_1",
            "SharesBox_2",
            "LastBox",
            "LargeTokensBox",
            "InsideTokenTray",
        }
        for name in expected:
            self.assertIn(name, labels)

    def test_usable_height_matches_scad(self) -> None:
        """Verify insert height respects board_thickness + box_hexes (46mm)."""
        build = project.build()
        tol = 1e-3
        for piece in build.pieces:
            if piece.position is None or piece.size is None:
                continue
            _, _, z = piece.position
            _, _, h = piece.size
            self.assertLessEqual(z + h, cuba_mod.usable_height + tol, f"{piece.label} exceeds usable height")

    def test_all_pieces_fit_within_box_bounds(self) -> None:
        """Verify no piece overflows the physical box dimensions."""
        build = project.build()
        tol = 1e-3
        for piece in build.pieces:
            if piece.position is None or piece.size is None:
                continue
            x, y, z = piece.position
            w, l, h = piece.size
            self.assertGreaterEqual(x, -tol, f"{piece.label} X < 0")
            self.assertGreaterEqual(y, -tol, f"{piece.label} Y < 0")
            self.assertGreaterEqual(z, -tol, f"{piece.label} Z < 0")
            self.assertLessEqual(x + w, box_width + tol, f"{piece.label} overflows box width ({x+w} > {box_width})")
            self.assertLessEqual(y + l, box_length + tol, f"{piece.label} overflows box length ({y+l} > {box_length})")
            self.assertLessEqual(z + h, box_height + tol, f"{piece.label} overflows box height ({z+h} > {box_height})")

    def test_inside_token_tray_nested_inside_large_tokens_box(self) -> None:
        """InsideTokenTray must sit on top of LargeTokensBox's lower body inside its full slipover lid."""
        build = project.build()
        parent = next(p for p in build.pieces if p.label == "LargeTokensBox" and p.kind == "body")
        child = next(p for p in build.pieces if p.label == "InsideTokenTray" and p.kind == "body")
        assert parent.position is not None and parent.size is not None
        assert child.position is not None and child.size is not None
        px, py, pz = parent.position
        pw, pl, ph = parent.size
        cx, cy, cz = child.position
        cw, cl, ch = child.size
        self.assertGreater(cx, px)
        self.assertGreater(cy, py)
        self.assertLess(cx + cw, px + pw)
        self.assertLess(cy + cl, py + pl)
        self.assertAlmostEqual(cz, pz + cuba_mod.large_body_h, places=3)
        self.assertLess(cz + ch, pz + ph)
