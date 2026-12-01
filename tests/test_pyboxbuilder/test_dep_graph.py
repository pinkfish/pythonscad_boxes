# SPDX-License-Identifier: Apache-2.0
"""Tests for scripts/dep_graph.py dependency tracking and change-impact analysis."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from scripts.dep_graph import DependencyGraph

REPO_ROOT = Path(__file__).resolve().parents[2]


class DependencyGraphTests(unittest.TestCase):
    """Verify per-game, per-test, and CI change-impact dependency tracking."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.graph = DependencyGraph(repo_root=REPO_ROOT)

    def test_discovers_all_games_and_box_types(self) -> None:
        self.assertGreaterEqual(len(self.graph.games), 39)
        self.assertIn("1835", self.graph.games)
        self.assertIn("stackable_hexes", self.graph.games)
        self.assertIn("SLIPOVER", self.graph.box_type_files)
        self.assertIn("pyboxbuilder/box/types/slipover.py", self.graph.box_type_files["SLIPOVER"])
        self.assertIn("pyboxbuilder/builders/slipover.py", self.graph.box_type_files["SLIPOVER"])

    def test_single_game_script_change_only_affects_that_game(self) -> None:
        report = self.graph.analyze_changes(["boxes/1835/1835.py"])
        self.assertEqual(report.affected_games, ["1835"])
        self.assertEqual(report.affected_game_tests, ["tests/test_pyboxbuilder/test_1835.py"])
        self.assertFalse(report.pyboxbuilder_changed)
        self.assertFalse(report.all_base_tests_selected)
        self.assertTrue(report.run_tests)
        self.assertTrue(report.run_lint_and_type)
        self.assertTrue(report.run_docs)
        # Cross-game invariant tests still run when a game changes
        self.assertIn("tests/test_pyboxbuilder/test_lid_contrast.py", report.affected_base_tests)
        # Unrelated base tests do NOT run
        self.assertNotIn("tests/test_pyboxbuilder/test_rounding.py", report.affected_base_tests)

    def test_single_game_asset_change_affects_that_game(self) -> None:
        report = self.graph.analyze_changes(["boxes/1835/assets/coin.svg"])
        self.assertEqual(report.affected_games, ["1835"])
        self.assertEqual(report.affected_game_tests, ["tests/test_pyboxbuilder/test_1835.py"])
        self.assertTrue(report.run_tests)
        self.assertTrue(report.run_docs)

    def test_box_type_change_only_affects_games_using_that_box_type(self) -> None:
        # Bayonet is not used by any current board-game insert
        bayonet_report = self.graph.analyze_changes(["pyboxbuilder/box/types/bayonet.py"])
        self.assertEqual(bayonet_report.affected_games, [])
        self.assertTrue(bayonet_report.pyboxbuilder_changed)
        self.assertTrue(bayonet_report.run_tests)
        self.assertIn("tests/test_pyboxbuilder/test_all_box_types.py", bayonet_report.affected_base_tests)

        # Slipover is used by 1835, but NOT by stackable_hexes (NO_LID only)
        slipover_report = self.graph.analyze_changes(["pyboxbuilder/box/types/slipover.py"])
        self.assertIn("1835", slipover_report.affected_games)
        self.assertNotIn("stackable_hexes", slipover_report.affected_games)
        self.assertIn("tests/test_pyboxbuilder/test_1835.py", slipover_report.affected_game_tests)
        self.assertNotIn("tests/test_pyboxbuilder/test_stackable_hexes.py", slipover_report.affected_game_tests)

    def test_core_module_change_affects_all_games(self) -> None:
        report = self.graph.analyze_changes(["pyboxbuilder/box/shell.py"])
        self.assertEqual(len(report.affected_games), len(self.graph.games))
        self.assertTrue(report.pyboxbuilder_changed)
        self.assertTrue(report.run_tests)
        self.assertTrue(report.run_docs)

    def test_docs_only_change_skips_tests_and_lint(self) -> None:
        report = self.graph.analyze_changes(["docs/index.rst"])
        self.assertEqual(report.affected_games, [])
        self.assertEqual(report.affected_base_tests, [])
        self.assertEqual(report.affected_game_tests, [])
        self.assertFalse(report.run_tests)
        self.assertFalse(report.run_lint_and_type)
        self.assertTrue(report.run_docs)

    def test_single_base_test_change_runs_only_that_test(self) -> None:
        report = self.graph.analyze_changes(["tests/test_pyboxbuilder/test_rounding.py"])
        self.assertEqual(report.affected_games, [])
        self.assertEqual(report.affected_game_tests, [])
        self.assertEqual(report.affected_base_tests, ["tests/test_pyboxbuilder/test_rounding.py"])
        self.assertFalse(report.pyboxbuilder_changed)
        self.assertFalse(report.all_base_tests_selected)
        self.assertTrue(report.run_tests)

    def test_shared_test_infra_selects_all_base_tests(self) -> None:
        report = self.graph.analyze_changes(["tests/conftest.py"])
        self.assertTrue(report.all_base_tests_selected)
        self.assertEqual(len(report.affected_base_tests), len(self.graph.base_tests))

    def test_cli_json_and_github_output(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts" / "dep_graph.py"),
                "--files",
                "boxes/1835/1835.py",
                "--format",
                "json",
            ],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertEqual(data["affected_games"], ["1835"])
        self.assertEqual(data["affected_game_tests"], ["tests/test_pyboxbuilder/test_1835.py"])

        gh_proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts" / "dep_graph.py"),
                "--files",
                "docs/index.rst",
                "--format",
                "github-output",
            ],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("run_tests=false", gh_proc.stdout)
        self.assertIn("run_docs=true", gh_proc.stdout)

    def test_pytest_changed_only_collects_only_affected_tests(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "tests/test_pyboxbuilder/",
                "--collect-only",
                "-q",
                "--changed-only",
                "--changed-files=boxes/1835/1835.py",
                "--ignore=tests/test_pyboxbuilder/render",
            ],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("test_1835.py", proc.stdout)
        self.assertNotIn("test_cascadero.py", proc.stdout)
        self.assertNotIn("test_rounding.py", proc.stdout)
