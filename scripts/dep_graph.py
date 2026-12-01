#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Dependency graph and change-impact analyzer for pyboxbuilder.

Builds a re-export-aware static dependency graph across ``pyboxbuilder/``,
``boxes/``, and ``tests/`` using only the Python standard library (no OpenSCAD
or third-party imports required), so it can run in milliseconds locally and in
GitHub Actions pre-flight jobs.

Capabilities:
1. **Per-game dependency trees**: tracks which ``pyboxbuilder/`` modules (box
   types, builders, lid/label/pattern/compartment/packing/project modules) and
   ``boxes/<game>/`` files each board-game insert depends on.
2. **Per-test dependency trees**: tracks which base tests and game tests are
   affected by any set of changed files.
3. **Selective regeneration & CI gating**: outputs affected games (for
   ``scripts/generate_box_docs.py --changed``), affected pytest targets, and
   GitHub Actions job flags (``--format github-output``).
"""

from __future__ import annotations

import argparse
import ast
import json
import subprocess
import sys
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent

# Core runtime modules that every Project / GeometryPipeline build exercises.
CORE_PROJECT_MODULES: tuple[str, ...] = (
    "pyboxbuilder/enums.py",
    "pyboxbuilder/precision.py",
    "pyboxbuilder/rounding.py",
    "pyboxbuilder/deps.py",
    "pyboxbuilder/box/base.py",
    "pyboxbuilder/box/shell.py",
    "pyboxbuilder/box/interior.py",
    "pyboxbuilder/box/registry.py",
    "pyboxbuilder/box/spec.py",
    "pyboxbuilder/box/validation.py",
    "pyboxbuilder/builders/_base.py",
    "pyboxbuilder/project/core.py",
    "pyboxbuilder/project/compiler.py",
    "pyboxbuilder/project/manifest.py",
    "pyboxbuilder/project/piece.py",
    "pyboxbuilder/project/pipeline.py",
    "pyboxbuilder/project/inventory.py",
    "pyboxbuilder/packing/guillotine.py",
    "pyboxbuilder/packing/layout.py",
    "pyboxbuilder/packing/cache.py",
    "pyboxbuilder/packing/spacer.py",
    "pyboxbuilder/export/exporter.py",
    "pyboxbuilder/export/geometry.py",
    "pyboxbuilder/export/layout_pdf.py",
    "pyboxbuilder/export/fingerprint.py",
    "pyboxbuilder/export/result.py",
)

# Files whose modification invalidates the entire base test suite.
GLOBAL_TEST_INFRA: frozenset[str] = frozenset({
    "pyproject.toml",
    "tests/conftest.py",
    "tests/mesh.py",
    "tests/test_pyboxbuilder/_spec.py",
    "tests/test_pyboxbuilder/__init__.py",
    "scripts/dep_graph.py",
    ".github/workflows/test.yml",
})

# Cross-game test files that scan all games under boxes/ rather than one game.
CROSS_GAME_TEST_FILES: frozenset[str] = frozenset({
    "tests/test_pyboxbuilder/test_lid_contrast.py",
    "tests/test_pyboxbuilder/test_inventory_and_boards.py",
    "tests/test_pyboxbuilder/test_ci_smoke.py",
})

# Non-game test files ignored by default CI runs (render/scratch/golden scripts).
NON_CI_TEST_FILES: frozenset[str] = frozenset({
    "tests/test_pyboxbuilder/scratch_test.py",
    "tests/test_pyboxbuilder/generate_golden.py",
    "tests/test_pyboxbuilder/_spec.py",
    "tests/test_pyboxbuilder/__init__.py",
    "tests/test_pyboxbuilder/invariants/__init__.py",
    "tests/test_pyboxbuilder/invariants/outlines.py",
})

# Feature token -> pyboxbuilder modules exercised when that feature is used.
FEATURE_MODULES: dict[str, tuple[str, ...]] = {
    "lid": (
        "pyboxbuilder/lid/builder.py",
        "pyboxbuilder/lid/decorate.py",
        "pyboxbuilder/lid/label.py",
        "pyboxbuilder/lid/color_layers.py",
    ),
    "pattern": (
        "pyboxbuilder/lid/pattern.py",
        "pyboxbuilder/lid/tilings.py",
    ),
    "compartments": (
        "pyboxbuilder/compartments/builder.py",
        "pyboxbuilder/compartments/carve.py",
        "pyboxbuilder/compartments/layout.py",
        "pyboxbuilder/compartments/sizing.py",
    ),
    "finger_cuts": (
        "pyboxbuilder/compartments/finger_cuts.py",
        "pyboxbuilder/compartments/finger_hole.py",
        "pyboxbuilder/compartments/finger_outline.py",
        "pyboxbuilder/compartments/finger_sweep.py",
    ),
    "elements": (
        "pyboxbuilder/compartments/element.py",
    ),
    "hex_grid": (
        "pyboxbuilder/compartments/hex_grid.py",
    ),
    "compartment_labels": (
        "pyboxbuilder/compartments/labels.py",
    ),
    "features": (
        "pyboxbuilder/box/features.py",
    ),
    "sleeves": (
        "pyboxbuilder/sleeves.py",
        "pyboxbuilder/helpers.py",
    ),
    "layout": (
        "pyboxbuilder/layout.py",
    ),
    "paths": (
        "pyboxbuilder/paths.py",
    ),
}


def _rel(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def _parse_ast(path: Path) -> ast.Module | None:
    try:
        return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (OSError, SyntaxError, UnicodeDecodeError):
        return None


def _module_name_for(rel_path: str) -> str:
    """Convert ``pyboxbuilder/box/base.py`` -> ``pyboxbuilder.box.base``."""
    p = rel_path[:-3] if rel_path.endswith(".py") else rel_path
    parts = p.split("/")
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def _resolve_relative_module(current_mod: str, is_pkg: bool, module: str | None, level: int) -> str:
    """Resolve a relative ``from ..foo import bar`` to an absolute module name."""
    if level == 0:
        return module or ""
    parts = current_mod.split(".") if current_mod else []
    if not is_pkg and parts:
        parts = parts[:-1]
    up = level - 1
    if up > 0:
        parts = parts[:-up] if up <= len(parts) else []
    if module:
        parts.extend(module.split("."))
    return ".".join(parts)


@dataclass
class ImpactReport:
    """Computed impact of a set of changed repository files."""

    changed_files: list[str]
    affected_games: list[str]
    affected_base_tests: list[str]
    affected_game_tests: list[str]
    all_base_tests_selected: bool
    pyboxbuilder_changed: bool
    run_tests: bool
    run_lint_and_type: bool
    run_docs: bool
    reasons: dict[str, list[str]] = field(default_factory=dict)

    @property
    def all_tests(self) -> list[str]:
        """Sorted combined list of affected base and game test files."""
        return sorted(set(self.affected_base_tests) | set(self.affected_game_tests))

    def to_dict(self) -> dict[str, Any]:
        """Serialize report to a JSON-compatible dictionary."""
        d = asdict(self)
        d["all_tests"] = self.all_tests
        return d


class DependencyGraph:
    """Re-export-aware dependency graph for ``pyboxbuilder``, ``boxes``, and ``tests``."""

    def __init__(self, repo_root: Path = REPO_ROOT) -> None:
        self.repo_root = repo_root.resolve()
        self.mod_to_file: dict[str, str] = {}
        self.file_to_mod: dict[str, str] = {}
        # Barrel __init__.py re-exports: pkg_mod -> {exported_name: (target_mod, orig_name)}
        self.reexports: dict[str, dict[str, tuple[str, str]]] = defaultdict(dict)
        # Direct local-file dependencies for every parsed .py file
        self.direct_deps: dict[str, set[str]] = defaultdict(set)
        # BoxType.<NAME> -> set of pyboxbuilder files (impl + builder)
        self.box_type_files: dict[str, set[str]] = defaultdict(set)
        # Game slug -> full transitive set of repo-relative dependency files
        self.game_deps: dict[str, set[str]] = {}
        # Game slug -> list of test files belonging to that game
        self.game_test_files: dict[str, list[str]] = defaultdict(list)
        # Base test file -> full transitive set of repo-relative dependency files
        self.base_test_deps: dict[str, set[str]] = {}
        # All discovered game slugs
        self.games: list[str] = []
        # All CI-eligible base test files
        self.base_tests: list[str] = []

        self._build()

    # ── Graph Construction ────────────────────────────────────────────────

    def _index_python_files(self) -> list[Path]:
        py_files: list[Path] = []
        for sub in ("pyboxbuilder", "boxes", "tests", "scripts"):
            base = self.repo_root / sub
            if not base.is_dir():
                continue
            for p in sorted(base.rglob("*.py")):
                # Skip caches, render outputs, and template directories
                parts = p.relative_to(self.repo_root).parts
                if "__pycache__" in parts or "_render_output" in parts:
                    continue
                rel = _rel(p, self.repo_root)
                mod = _module_name_for(rel)
                self.mod_to_file[mod] = rel
                self.file_to_mod[rel] = mod
                py_files.append(p)
        return py_files

    def _collect_reexports(self, py_files: list[Path]) -> None:
        """Index re-export statements in package ``__init__.py`` files."""
        for p in py_files:
            if p.name != "__init__.py":
                continue
            rel = _rel(p, self.repo_root)
            pkg_mod = self.file_to_mod[rel]
            tree = _parse_ast(p)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    target = _resolve_relative_module(pkg_mod, True, node.module, node.level)
                    if not target:
                        continue
                    for alias in node.names:
                        if alias.name == "*":
                            continue
                        exported = alias.asname or alias.name
                        self.reexports[pkg_mod][exported] = (target, alias.name)

    def _resolve_symbol_to_file(self, mod_name: str, symbol: str) -> str | None:
        """Resolve ``(mod_name, symbol)`` through barrel ``__init__.py`` re-exports."""
        seen: set[tuple[str, str]] = set()
        cur_mod, cur_sym = mod_name, symbol
        while (cur_mod, cur_sym) not in seen:
            seen.add((cur_mod, cur_sym))
            # Check if cur_mod.cur_sym is itself a submodule
            sub_mod = f"{cur_mod}.{cur_sym}" if cur_mod else cur_sym
            if sub_mod in self.mod_to_file:
                return self.mod_to_file[sub_mod]
            # Follow barrel re-export if present
            if cur_mod in self.reexports and cur_sym in self.reexports[cur_mod]:
                cur_mod, cur_sym = self.reexports[cur_mod][cur_sym]
                continue
            # Otherwise the symbol is defined directly in cur_mod
            if cur_mod in self.mod_to_file:
                return self.mod_to_file[cur_mod]
            return None
        return self.mod_to_file.get(cur_mod)

    def _discover_box_type_registry(self) -> None:
        """AST-scan ``pyboxbuilder/box/types/*.py`` for ``@register_box(BoxType.X, builder=Y)``."""
        types_dir = self.repo_root / "pyboxbuilder" / "box" / "types"
        if not types_dir.is_dir():
            return
        for p in sorted(types_dir.glob("*.py")):
            if p.name == "__init__.py":
                continue
            rel = _rel(p, self.repo_root)
            tree = _parse_ast(p)
            if tree is None:
                continue
            # Map local imported symbol names in this file to their defining file
            local_sym_file: dict[str, str] = {}
            mod = self.file_to_mod[rel]
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    target = _resolve_relative_module(mod, False, node.module, node.level)
                    for alias in node.names:
                        if alias.name == "*":
                            continue
                        resolved = self._resolve_symbol_to_file(target, alias.name)
                        if resolved:
                            local_sym_file[alias.asname or alias.name] = resolved

            for node in ast.walk(tree):
                if not isinstance(node, ast.Call):
                    continue
                func_name = (
                    node.func.id
                    if isinstance(node.func, ast.Name)
                    else node.func.attr
                    if isinstance(node.func, ast.Attribute)
                    else None
                )
                if func_name != "register_box" or not node.args:
                    continue
                arg0 = node.args[0]
                if (
                    isinstance(arg0, ast.Attribute)
                    and isinstance(arg0.value, ast.Name)
                    and arg0.value.id == "BoxType"
                ):
                    bt_name = arg0.attr
                    self.box_type_files[bt_name].add(rel)
                    for kw in node.keywords:
                        if kw.arg == "builder" and isinstance(kw.value, ast.Name):
                            builder_file = local_sym_file.get(kw.value.id)
                            if builder_file:
                                self.box_type_files[bt_name].add(builder_file)

    def _extract_file_imports(self, p: Path) -> set[str]:
        """Extract direct local-file dependencies for a Python file (re-export aware)."""
        rel = _rel(p, self.repo_root)
        is_pkg = p.name == "__init__.py"
        mod = self.file_to_mod[rel]
        tree = _parse_ast(p)
        if tree is None:
            return set()

        deps: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    target_file = self.mod_to_file.get(alias.name)
                    if target_file and target_file != rel:
                        deps.add(target_file)
            elif isinstance(node, ast.ImportFrom):
                target_mod = _resolve_relative_module(mod, is_pkg, node.module, node.level)
                if not target_mod:
                    continue
                # If importing from a barrel __init__.py, resolve each symbol directly
                # to its defining module so unrelated siblings aren't pulled in.
                is_barrel = target_mod in self.reexports
                if is_barrel:
                    barrel_file = self.mod_to_file.get(target_mod)
                    if barrel_file and barrel_file != rel:
                        deps.add(barrel_file)
                    for alias in node.names:
                        if alias.name == "*":
                            # Star import pulls in everything re-exported
                            for sym in self.reexports[target_mod]:
                                rf = self._resolve_symbol_to_file(target_mod, sym)
                                if rf and rf != rel:
                                    deps.add(rf)
                        else:
                            rf = self._resolve_symbol_to_file(target_mod, alias.name)
                            if rf and rf != rel:
                                deps.add(rf)
                else:
                    target_file = self.mod_to_file.get(target_mod)
                    if target_file and target_file != rel:
                        deps.add(target_file)
                    for alias in node.names:
                        if alias.name == "*":
                            continue
                        sub_mod = f"{target_mod}.{alias.name}"
                        if sub_mod in self.mod_to_file and self.mod_to_file[sub_mod] != rel:
                            deps.add(self.mod_to_file[sub_mod])
        return deps

    def _extract_box_types_and_features(self, p: Path) -> tuple[set[str], set[str]]:
        """AST-scan a file for ``BoxType.<NAME>`` references and feature tokens."""
        tree = _parse_ast(p)
        if tree is None:
            return set(), set()

        box_types: set[str] = set()
        features: set[str] = set()

        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute):
                if isinstance(node.value, ast.Name) and node.value.id == "BoxType":
                    box_types.add(node.attr)
                elif node.attr in ("compartment", "well", "cards"):
                    features.add("compartments")
                elif node.attr in ("finger_hole",):
                    features.add("finger_cuts")
                elif node.attr == "card_box":
                    box_types.add("SLIDING")
                    features.add("compartments")
                elif node.attr == "hex_grid":
                    features.add("hex_grid")
            elif isinstance(node, ast.Name):
                name = node.id
                if name in ("LidBuilder", "LabelMode", "LabelShape", "LabelFinial"):
                    features.add("lid")
                elif name in ("PatternBuilder", "PatternType"):
                    features.add("pattern")
                elif name in ("FingerCut", "ScoopSide", "Cut"):
                    features.add("finger_cuts")
                elif name in ("CompartmentElement", "ElementShape", "pack_elements", "grid_pack"):
                    features.add("elements")
                elif name in (
                    "StackableMode",
                    "StackableShape",
                    "InterlockType",
                    "MagnetType",
                    "CatchType",
                    "HingeCatchType",
                ):
                    features.add("features")
                elif name in ("CardSize", "CardSpec", "SleeveType", "Sleeve", "find_sleeve", "resolve_sleeved_card"):
                    features.add("sleeves")
                elif name in ("rows", "columns", "stack", "polygon_grid"):
                    features.add("layout")
            elif isinstance(node, ast.keyword):
                if node.arg == "lid":
                    features.add("lid")
                elif node.arg in ("pattern", "backing_pattern", "pattern_color", "pattern_colors"):
                    features.add("pattern")
                elif node.arg in ("cut", "finger_holes"):
                    features.add("finger_cuts")
                elif node.arg == "elements":
                    features.add("elements")
                elif node.arg in ("stackable", "interlock_type", "magnet_type", "catch_type"):
                    features.add("features")
                elif node.arg in ("path",):
                    features.add("paths")
                elif node.arg in ("floor_label", "compartment_label"):
                    features.add("compartment_labels")

        return box_types, features

    def _transitive_closure(self, seed_files: Iterable[str]) -> set[str]:
        """Compute transitive dependency closure, without expanding barrel ``__init__.py`` files."""
        visited: set[str] = set()
        stack = list(seed_files)
        # Dispatcher modules that dynamically or conditionally dispatch across
        # box types; their references to specific box_type/builder modules
        # should not taint games/tests that do not use those box types.
        dispatcher_modules = {
            "pyboxbuilder/project/pipeline.py",
            "pyboxbuilder/project/core.py",
            "pyboxbuilder/box/registry.py",
        }
        while stack:
            cur = stack.pop()
            if cur in visited:
                continue
            visited.add(cur)
            # Never expand outgoing re-export edges of a barrel __init__.py
            mod = self.file_to_mod.get(cur, "")
            if cur.endswith("/__init__.py") and mod in self.reexports:
                continue
            for nxt in self.direct_deps.get(cur, ()):
                if cur in dispatcher_modules and (
                    nxt.startswith("pyboxbuilder/box/types/")
                    or nxt.startswith("pyboxbuilder/builders/")
                ):
                    continue
                if nxt not in visited:
                    stack.append(nxt)
        return visited

    def _build(self) -> None:
        py_files = self._index_python_files()
        self._collect_reexports(py_files)
        self._discover_box_type_registry()

        for p in py_files:
            rel = _rel(p, self.repo_root)
            self.direct_deps[rel] = self._extract_file_imports(p)

        # 1. Discover games under boxes/<game>/
        boxes_dir = self.repo_root / "boxes"
        if boxes_dir.is_dir():
            self.games = sorted(
                d.name
                for d in boxes_dir.iterdir()
                if d.is_dir() and not d.name.startswith("_") and (d / f"{d.name}.py").is_file()
            )

        for slug in self.games:
            game_dir = boxes_dir / slug
            game_script = game_dir / f"{slug}.py"
            game_rel = _rel(game_script, self.repo_root)

            seeds: set[str] = {game_rel}
            # Every non-cache file inside boxes/<game>/ (including assets/*.svg)
            for f in game_dir.rglob("*"):
                if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store":
                    seeds.add(_rel(f, self.repo_root))

            # Core project/pipeline/packing modules
            for core_mod in CORE_PROJECT_MODULES:
                if (self.repo_root / core_mod).is_file():
                    seeds.add(core_mod)

            # Every project may auto-generate spacers (NoLidBox)
            seeds.update(self.box_type_files.get("NO_LID", set()))

            # Used box types and features across all .py files in boxes/<game>/
            for py_f in game_dir.rglob("*.py"):
                if "__pycache__" in py_f.parts:
                    continue
                bts, feats = self._extract_box_types_and_features(py_f)
                for bt in bts:
                    seeds.update(self.box_type_files.get(bt, set()))
                for feat in feats:
                    for mod_path in FEATURE_MODULES.get(feat, ()):
                        if (self.repo_root / mod_path).is_file():
                            seeds.add(mod_path)

            self.game_deps[slug] = self._transitive_closure(seeds)

        # 2. Discover tests under tests/test_pyboxbuilder/
        tests_dir = self.repo_root / "tests" / "test_pyboxbuilder"
        game_set = set(self.games)
        if tests_dir.is_dir():
            for p in sorted(tests_dir.rglob("*.py")):
                rel = _rel(p, self.repo_root)
                parts = p.relative_to(tests_dir).parts
                if "__pycache__" in parts or "render" in parts or "_render_output" in parts:
                    continue
                if rel in NON_CI_TEST_FILES or not p.name.startswith("test_"):
                    continue

                stem_cand = p.stem.removeprefix("test_")
                if stem_cand in game_set:
                    self.game_test_files[stem_cand].append(rel)
                    continue

                # Base test (or cross-game test)
                self.base_tests.append(rel)
                seeds = {rel}
                bts, feats = self._extract_box_types_and_features(p)
                for bt in bts:
                    seeds.update(self.box_type_files.get(bt, set()))
                for feat in feats:
                    for mod_path in FEATURE_MODULES.get(feat, ()):
                        if (self.repo_root / mod_path).is_file():
                            seeds.add(mod_path)
                # If a base test imports pyboxbuilder.box.registry or tests all box types,
                # pull in all box type modules.
                if "pyboxbuilder/box/registry.py" in self.direct_deps.get(rel, set()):
                    for bt_files in self.box_type_files.values():
                        seeds.update(bt_files)
                self.base_test_deps[rel] = self._transitive_closure(seeds)

    # ── Querying & Change Impact ──────────────────────────────────────────

    def reverse_game_deps(self, file_path: str) -> list[str]:
        """Return sorted game slugs that depend on ``file_path``."""
        norm = file_path.lstrip("./")
        return sorted(slug for slug, deps in self.game_deps.items() if norm in deps)

    def reverse_base_test_deps(self, file_path: str) -> list[str]:
        """Return sorted base test files that depend on ``file_path``."""
        norm = file_path.lstrip("./")
        return sorted(t for t, deps in self.base_test_deps.items() if norm in deps)

    def analyze_changes(self, changed_files: Iterable[str]) -> ImpactReport:
        """Compute affected games, base tests, game tests, and CI flags."""
        norm_files = sorted({f.strip().lstrip("./") for f in changed_files if f and f.strip()})
        changed_set = set(norm_files)
        reasons: dict[str, list[str]] = defaultdict(list)

        pyboxbuilder_changed = any(f.startswith("pyboxbuilder/") for f in norm_files)
        boxes_changed = any(f.startswith("boxes/") for f in norm_files)
        global_infra_changed = bool(changed_set & GLOBAL_TEST_INFRA)

        # 1. Affected games
        affected_games_set: set[str] = set()
        for slug, deps in self.game_deps.items():
            hits = sorted(changed_set & deps)
            if hits:
                affected_games_set.add(slug)
                reasons[f"game:{slug}"].extend(hits)

        # If scripts/generate_box_docs.py changed, docs regen might need games,
        # but game unit tests don't depend on generate_box_docs.py.

        # 2. Affected game tests
        affected_game_tests_set: set[str] = set()
        for slug in affected_games_set:
            for t in self.game_test_files.get(slug, ()):
                affected_game_tests_set.add(t)
                reasons[t].append(f"game:{slug}")

        # Direct edits to a game's test file
        for test_files in self.game_test_files.values():
            for t in test_files:
                if t in changed_set:
                    affected_game_tests_set.add(t)
                    reasons[t].append(t)

        # 3. Affected base tests
        affected_base_tests_set: set[str] = set()
        if global_infra_changed:
            affected_base_tests_set.update(self.base_tests)
            infra_hits = sorted(changed_set & GLOBAL_TEST_INFRA)
            for t in self.base_tests:
                reasons[t].extend(infra_hits)
        else:
            for t, deps in self.base_test_deps.items():
                hits = sorted(changed_set & deps)
                if hits:
                    affected_base_tests_set.add(t)
                    reasons[t].extend(hits)
            # Cross-game tests run whenever any game under boxes/ changed
            if boxes_changed:
                for t in CROSS_GAME_TEST_FILES:
                    if t in self.base_test_deps:
                        affected_base_tests_set.add(t)
                        reasons[t].append("boxes/*")

        affected_games = sorted(affected_games_set)
        affected_base_tests = sorted(affected_base_tests_set)
        affected_game_tests = sorted(affected_game_tests_set)
        all_base_selected = bool(self.base_tests) and (
            len(affected_base_tests) == len(self.base_tests)
        )

        # 4. CI workflow job flags
        run_tests = bool(affected_base_tests or affected_game_tests)
        run_lint_and_type = any(
            (
                f.endswith(".py")
                and (
                    f.startswith("pyboxbuilder/")
                    or f.startswith("boxes/")
                    or f.startswith("scripts/")
                    or f.startswith("tests/")
                )
            )
            or f in ("pyproject.toml", ".github/workflows/checks.yml", ".pre-commit-config.yaml")
            for f in norm_files
        )
        run_docs = any(
            f.startswith("docs/")
            or f.startswith("pyboxbuilder/")
            or f.startswith("boxes/")
            or f in (
                "scripts/generate_box_docs.py",
                "scripts/generate_docs_stls.py",
                "pyproject.toml",
                ".github/workflows/checks.yml",
            )
            for f in norm_files
        )

        return ImpactReport(
            changed_files=norm_files,
            affected_games=affected_games,
            affected_base_tests=affected_base_tests,
            affected_game_tests=affected_game_tests,
            all_base_tests_selected=all_base_selected,
            pyboxbuilder_changed=pyboxbuilder_changed,
            run_tests=run_tests,
            run_lint_and_type=run_lint_and_type,
            run_docs=run_docs,
            reasons=dict(reasons),
        )


def git_changed_files(
    base: str,
    repo_root: Path = REPO_ROOT,
    include_working_tree: bool = False,
) -> list[str]:
    """Return repository-relative paths changed since ``base``."""
    files: set[str] = set()
    # Try three-dot merge-base diff first, fall back to two-dot diff
    for diff_spec in (f"{base}...HEAD", f"{base}..HEAD"):
        proc = subprocess.run(
            ["git", "diff", "--name-only", diff_spec],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0:
            files.update(line.strip() for line in proc.stdout.splitlines() if line.strip())
            break

    if include_working_tree:
        for cmd in (
            ["git", "diff", "--name-only"],
            ["git", "diff", "--name-only", "--cached"],
            ["git", "ls-files", "--others", "--exclude-standard"],
        ):
            proc = subprocess.run(
                cmd,
                cwd=repo_root,
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode == 0:
                files.update(line.strip() for line in proc.stdout.splitlines() if line.strip())

    return sorted(files)


def _format_summary(report: ImpactReport) -> str:
    lines = [
        f"Changed files ({len(report.changed_files)}):",
        *(f"  - {f}" for f in report.changed_files),
        "",
        f"Affected games to regenerate/test ({len(report.affected_games)}):",
        *(f"  - {g}  (via {', '.join(report.reasons.get(f'game:{g}', [])[:3])})" for g in report.affected_games),
        "",
        f"Affected base tests ({len(report.affected_base_tests)}):",
        *(f"  - {t}" for t in report.affected_base_tests),
        "",
        f"Affected game tests ({len(report.affected_game_tests)}):",
        *(f"  - {t}" for t in report.affected_game_tests),
        "",
        "CI flags:",
        f"  run_tests={report.run_tests}",
        f"  run_lint_and_type={report.run_lint_and_type}",
        f"  run_docs={report.run_docs}",
        f"  pyboxbuilder_changed={report.pyboxbuilder_changed}",
        f"  all_base_tests_selected={report.all_base_tests_selected}",
    ]
    return "\n".join(lines)


def _format_github_output(report: ImpactReport) -> str:
    def _b(v: bool) -> str:
        return "true" if v else "false"

    pairs = [
        ("run_tests", _b(report.run_tests)),
        ("run_lint_and_type", _b(report.run_lint_and_type)),
        ("run_docs", _b(report.run_docs)),
        ("pyboxbuilder_changed", _b(report.pyboxbuilder_changed)),
        ("all_base_tests_selected", _b(report.all_base_tests_selected)),
        ("affected_games", " ".join(report.affected_games)),
        ("affected_base_tests", " ".join(report.affected_base_tests)),
        ("affected_game_tests", " ".join(report.affected_game_tests)),
        ("all_tests", " ".join(report.all_tests)),
        ("affected_games_count", str(len(report.affected_games))),
        ("affected_base_tests_count", str(len(report.affected_base_tests))),
        ("affected_game_tests_count", str(len(report.affected_game_tests))),
    ]
    return "\n".join(f"{k}={v}" for k, v in pairs) + "\n"


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for dependency graph inspection and change-impact analysis."""
    parser = argparse.ArgumentParser(
        description="Analyze pyboxbuilder dependency trees and change impact.",
    )
    parser.add_argument(
        "--base",
        default="origin/main",
        help="Git base ref to diff against (default: origin/main).",
    )
    parser.add_argument(
        "--working-tree",
        action="store_true",
        help="Include unstaged, staged, and untracked working-tree changes.",
    )
    parser.add_argument(
        "--files",
        nargs="*",
        default=None,
        help="Explicit list of changed repo-relative files (bypasses git diff).",
    )
    parser.add_argument(
        "--format",
        choices=("summary", "json", "games", "tests", "base-tests", "game-tests", "github-output"),
        default="summary",
        help="Output format (default: summary).",
    )
    parser.add_argument(
        "--show-game",
        default=None,
        help="Print the dependency tree for a single game slug and exit.",
    )
    parser.add_argument(
        "--show-reverse",
        default=None,
        help="Print all games and base tests that depend on a given repo-relative file and exit.",
    )
    args = parser.parse_args(argv)

    graph = DependencyGraph()

    if args.show_game:
        deps = sorted(graph.game_deps.get(args.show_game, set()))
        if not deps:
            print(f"Unknown game: {args.show_game}", file=sys.stderr)
            return 1
        if args.format == "json":
            print(json.dumps({"game": args.show_game, "dependencies": deps}, indent=2))
        else:
            print(f"Dependencies for {args.show_game} ({len(deps)} files):")
            for d in deps:
                print(f"  - {d}")
        return 0

    if args.show_reverse:
        target = args.show_reverse.lstrip("./")
        games = graph.reverse_game_deps(target)
        tests = graph.reverse_base_test_deps(target)
        if args.format == "json":
            print(json.dumps({"file": target, "games": games, "base_tests": tests}, indent=2))
        else:
            print(f"Reverse dependencies for {target}:")
            print(f"  Games ({len(games)}): {', '.join(games) if games else '(none)'}")
            print(f"  Base tests ({len(tests)}): {', '.join(tests) if tests else '(none)'}")
        return 0

    changed = (
        args.files
        if args.files is not None
        else git_changed_files(args.base, include_working_tree=args.working_tree)
    )
    report = graph.analyze_changes(changed)

    if args.format == "json":
        print(json.dumps(report.to_dict(), indent=2))
    elif args.format == "games":
        print(" ".join(report.affected_games))
    elif args.format == "tests":
        print(" ".join(report.all_tests))
    elif args.format == "base-tests":
        print(" ".join(report.affected_base_tests))
    elif args.format == "game-tests":
        print(" ".join(report.affected_game_tests))
    elif args.format == "github-output":
        sys.stdout.write(_format_github_output(report))
    else:
        print(_format_summary(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
