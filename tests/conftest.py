# SPDX-License-Identifier: Apache-2.0
"""pytest configuration and hooks."""

from __future__ import annotations

import os
import sys
from functools import lru_cache
from pathlib import Path

import pytest

_tests_dir = str(Path(__file__).resolve().parent)
if _tests_dir not in sys.path:
    sys.path.insert(0, _tests_dir)

_repo_root = str(Path(__file__).resolve().parent.parent)
if _repo_root not in sys.path:
    sys.path.insert(0, _repo_root)

FAST_FILES = {
    "test_builders.py",
    "test_helpers.py",
    "test_layout.py",
    "test_packing.py",
    "test_precision.py",
    "test_enums.py",
    "test_project.py",
    "test_project_coverage.py",
    "test_outline_invariants.py",
    "test_presets.py",
}


@lru_cache(maxsize=1)
def get_box_example_names() -> set[str]:
    """Return the set of game directory names in the boxes/ folder."""
    repo_root = Path(__file__).resolve().parent.parent
    boxes_dir = repo_root / "boxes"
    if not boxes_dir.is_dir():
        return set()
    return {d.name for d in boxes_dir.iterdir() if d.is_dir() and not d.name.startswith("_")}


def is_box_example_path(path: str | Path) -> bool:
    """Return True if path represents a game box insert test suite."""
    p = Path(str(path))
    if not p.name.endswith(".py"):
        return False
    if p.name in ("test_ci_smoke.py", "test_quickstart.py"):
        return True
    box_names = get_box_example_names()
    cand = p.stem.replace("test_", "")
    return cand in box_names


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register custom CLI options."""
    parser.addoption(
        "--base-only",
        action="store_true",
        default=False,
        help="Run only pyboxbuilder base tests, skipping game box insert tests in boxes/ and test_ci_smoke.py",
    )
    parser.addoption(
        "--changed-only",
        action="store_true",
        default=False,
        help="Run only base and game tests affected by git changes since --changed-base (via scripts/dep_graph.py).",
    )
    parser.addoption(
        "--changed-base",
        action="store",
        default="origin/main",
        help="Git base ref used by --changed-only (default: origin/main).",
    )
    parser.addoption(
        "--changed-files",
        action="store",
        default=None,
        help="Optional comma-separated repo-relative changed file list for --changed-only (bypasses git diff).",
    )


def pytest_configure(config: pytest.Config) -> None:
    """Precompute the allowed test file set when --changed-only is active."""
    config._changed_allowed_tests = None  # type: ignore[attr-defined]
    if not config.getoption("--changed-only", default=False):
        return
    from scripts.dep_graph import DependencyGraph, git_changed_files

    repo_root = Path(__file__).resolve().parent.parent
    explicit = config.getoption("--changed-files", default=None)
    if explicit is not None:
        changed = [f.strip() for f in explicit.split(",") if f.strip()]
    else:
        base = config.getoption("--changed-base", default="origin/main")
        changed = git_changed_files(base, repo_root=repo_root, include_working_tree=True)

    report = DependencyGraph(repo_root=repo_root).analyze_changes(changed)
    config._changed_allowed_tests = {  # type: ignore[attr-defined]
        (repo_root / rel).resolve() for rel in report.all_tests
    }


def pytest_ignore_collect(collection_path: Path, config: pytest.Config) -> bool | None:
    """Skip game box insert tests when --base-only is active, or unaffected tests under --changed-only."""
    if config.getoption("--base-only", default=False) and is_box_example_path(collection_path):
        return True
    allowed: set[Path] | None = getattr(config, "_changed_allowed_tests", None)
    if (
        allowed is not None
        and collection_path.is_file()
        and collection_path.suffix == ".py"
        and collection_path.name.startswith("test_")
        and collection_path.resolve() not in allowed
    ):
        return True
    return None


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Dynamically assign markers to tests based on whitelist and box detection."""
    base_only = config.getoption("--base-only", default=False)
    deselected = []
    selected = []
    for item in items:
        filename = os.path.basename(item.fspath.strpath)
        if filename in FAST_FILES:
            item.add_marker(pytest.mark.fast)
        else:
            item.add_marker(pytest.mark.render)
        if is_box_example_path(item.fspath.strpath):
            item.add_marker(pytest.mark.box_example)
            if base_only:
                deselected.append(item)
                continue
        selected.append(item)

    if deselected:
        config.hook.pytest_deselected(items=deselected)
        items[:] = selected
