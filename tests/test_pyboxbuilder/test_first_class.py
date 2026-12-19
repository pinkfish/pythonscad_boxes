# SPDX-License-Identifier: Apache-2.0
"""Tests for the First Class board game insert."""

import unittest

from boxes.first_class.first_class import (
    box_height,
    box_length,
    box_width,
    project,
    usable_height,
)
from pyboxbuilder import BoxType


class TestFirstClass(unittest.TestCase):
    """Test suite for First Class project build and layout."""

    def test_build_completes(self) -> None:
        """Verify the project builds all pieces without errors."""
        build = project.build()
        self.assertGreaterEqual(len(build.pieces), 42)

    def test_box_labels_present(self) -> None:
        """Verify all 21 boxes from first_class.scad are generated."""
        labels = {b.label for b in project._boxes}
        expected = {
            "PlayerBox_yellow",
            "PlayerBox_blue",
            "PlayerBox_red",
            "PlayerBox_green",
            "MoneyBox",
            "EvidenceBox",
            "CardBox_ModuleA",
            "CardBox_ModuleB",
            "CardBox_ModuleC",
            "CardBox_ModuleD",
            "CardBox_ModuleE",
            "CardBox_BaseCards_1",
            "CardBox_BaseCards_2",
            "CardBox_EvidenceAndMail",
            "CardBox_Railroad01",
            "CardBox_Railroad24",
            "CardBox_Railroad712",
            "CardBox_Whodunit",
            "CardBox_GameEnd",
            "StartTileCardBox",
            "LocomotiveTileBox",
        }
        self.assertEqual(labels, expected)

    def test_money_and_evidence_boxes_use_filament_hinge(self) -> None:
        """Verify MoneyBox and EvidenceBox are filament-hinge boxes."""
        by_label = {b.label: b for b in project._boxes}
        self.assertEqual(by_label["MoneyBox"].box_type, BoxType.FILAMENT_HINGE)
        self.assertEqual(by_label["EvidenceBox"].box_type, BoxType.FILAMENT_HINGE)

    def test_automatic_spacers_generated(self) -> None:
        """Verify automatic spacers are generated from leftover volume."""
        build = project.build()
        spacers = [p for p in build.pieces if "spacer" in p.label.lower() or p.kind == "spacer"]
        self.assertGreater(len(spacers), 0)

    def test_all_pieces_fit_within_box_bounds(self) -> None:
        """Verify no piece overflows the physical box dimensions or usable height."""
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
            self.assertLessEqual(
                z + h,
                usable_height + tol,
                f"{piece.label} overflows usable height ({z + h} > {usable_height})",
            )
            self.assertLessEqual(z + h, box_height + tol, f"{piece.label} overflows box height ({z+h} > {box_height})")
