# SPDX-License-Identifier: Apache-2.0
"""Tests verifying pyboxbuilder box types build cleanly under pybosl2's SDF backend."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pybosl2
import pytest

from pyboxbuilder import (
    Box,
    BoxType,
    CardBox,
    LidBuilder,
    MagnetType,
    PatternBuilder,
    PatternType,
    Project,
)

_L_PATH = (
    (0.0, 0.0),
    (55.0, 0.0),
    (55.0, 25.0),
    (25.0, 25.0),
    (25.0, 55.0),
    (0.0, 55.0),
)


@pytest.mark.parametrize("box_type", list(BoxType), ids=lambda bt: bt.value)
def test_every_box_type_builds_on_sdf_backend(box_type: BoxType) -> None:
    """Every BoxType produces SdfSolid geometry when pybosl2's 'sdf' backend is active."""
    kw: dict[str, object] = {"size": (65.0, 55.0, 26.0)}
    if box_type in (BoxType.PATH, BoxType.CAP_PATH, BoxType.SLIPOVER_PATH):
        kw["path"] = _L_PATH
    if box_type is BoxType.MAGNETIC:
        kw["magnet_type"] = MagnetType.ROUND
    if box_type not in (
        BoxType.NO_LID,
        BoxType.PATH,
        BoxType.CARD_TRAY,
        BoxType.PRINT_IN_PLACE_HINGE,
        BoxType.INSET_HINGE,
        BoxType.SLEEVE_DRAWER,
    ):
        # 2D text() is CSG-only in pybosl2; omit lid text so SDF builds cleanly
        kw["lid"] = LidBuilder(text="", pattern=PatternBuilder(PatternType.SOLID))

    with pybosl2.use_backend("sdf"):
        p = Project("SdfAllTypes")
        p.box(box_type, "B", **kw)
        build = p.build()
        assert build.pieces
        for piece in build.pieces:
            solid = piece.solid
            if piece.kind == "lid":
                dec, _ = p._decorated_lid(piece, "single")
                solid = dec if dec is not None else solid
            assert solid is not None
            assert type(solid).__name__ == "SdfSolid"


def test_sdf_compartments_cards_and_hex_lid() -> None:
    """Compartments, holds_pieces scoops, card push-through holes, and hex lids work on SDF."""
    with pybosl2.use_backend("sdf"):
        p = Project("SdfFeatures")
        tray = p.box(BoxType.NO_LID, "Tokens", size=(80.0, 60.0, 25.0))
        tray.compartment("A", width_ratio=0.5, holds_pieces=True)
        tray.compartment("B", width_ratio=0.5, holds_pieces=True)

        deck = p.box(
            BoxType.SLIDING,
            "Cards",
            size=(70.0, 96.0, 35.0),
            lid=LidBuilder(pattern=PatternBuilder(PatternType.HEX)),
        )
        deck.cards("Deck", count=50, size=(63.5, 88.0))

        p.box(
            BoxType.CARD_TRAY,
            "AngledTray",
            size=(72.0, 100.0, 60.0),
            card_tilt_angle=20.0,
            divider_slots=2,
        )

        build = p.build()
        assert len(build.pieces) == 4
        for piece in build.pieces:
            solid = piece.solid
            if piece.kind == "lid":
                dec, _ = p._decorated_lid(piece, "single")
                solid = dec if dec is not None else solid
            assert solid is not None
            assert type(solid).__name__ == "SdfSolid"


def test_pack_csg_export_sdf_workflow(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Project(export_backend='sdf', sdf_res=5) previews in CSG and exports SdfSolid with res=5."""
    from pyboxbuilder.export.exporter import BoxExporter

    recorded: list[tuple[str, str, str, Any, str]] = []

    def fake_write_piece(
        self: BoxExporter,
        label: str,
        part: str,
        mode: str,
        solid: Any = None,
        inserts: Any = None,
        size: Any = None,
        fingerprint: str = "",
        force: bool = False,
        geometry_check: bool = True,
    ) -> None:
        recorded.append((label, part, mode, solid, fingerprint))
        self.state.written.append(f"{self.game}/{mode}/{label}_{part}.3mf")

    monkeypatch.setattr(BoxExporter, "write_piece", fake_write_piece)

    p = Project("PackCsgExportSdf", export_backend="sdf", sdf_res=5)
    p.box(
        BoxType.SLIDING,
        "Tokens",
        size=(60.0, 50.0, 24.0),
        lid=LidBuilder(pattern=PatternBuilder(PatternType.HEX)),
    )

    # Preview uses CSG by default
    preview = p.preview_pieces(show_lids=True)
    assert preview
    assert all(type(pp.solid).__name__ == "CsgSolid" for pp in preview)

    # Export uses SDF (res=5) for bodies and CSG for lids
    res = p.export(out_dir=tmp_path, force=True)
    assert res.total_files == 4  # body + lid x (mmu, single)
    assert len(recorded) == 4
    sdf_fps: dict[tuple[str, str, str], str] = {}
    for label, part, mode, solid, fp in recorded:
        if part == "lid":
            assert type(solid).__name__ == "CsgSolid"
        else:
            assert type(solid).__name__ == "SdfSolid"
            assert solid.res == 5
        sdf_fps[(label, part, mode)] = fp

    # Switching back to CSG export produces CSG solids and a distinct fingerprint for bodies
    recorded.clear()
    p.export(out_dir=tmp_path, force=True, backend="csg")
    assert len(recorded) == 4
    for label, part, mode, solid, fp in recorded:
        assert type(solid).__name__ == "CsgSolid"
        if part == "lid":
            assert fp == sdf_fps[(label, part, mode)]
        else:
            assert fp != sdf_fps[(label, part, mode)]


def test_show_uses_backend_and_sdf_res(monkeypatch: pytest.MonkeyPatch) -> None:
    """Project.show(backend='sdf', sdf_res=4) builds SdfSolid and applies res before show()."""
    from pybosl2.sdf.shapes3d import SdfSolid

    shown: list[SdfSolid] = []
    monkeypatch.setattr(SdfSolid, "show", lambda self: shown.append(self))

    p = Project("ShowSdf", backend="sdf", sdf_res=4)
    p.box(BoxType.NO_LID, "Tray", size=(50.0, 40.0, 20.0))
    p.show()
    assert len(shown) == 1
    assert shown[0].res == 4

    shown.clear()
    p.show(sdf_res=7)
    assert len(shown) == 1
    assert shown[0].res == 7


def test_backend_validation_errors(tmp_path: Path) -> None:
    """Invalid backend names and non-positive sdf_res raise ValueError."""
    p = Project("BadBackend")
    p.box(BoxType.NO_LID, "Tray", size=(40.0, 40.0, 20.0))

    with pytest.raises(ValueError, match="Unsupported geometry backend"):
        p.export(out_dir=tmp_path, backend="bogus")

    with pytest.raises(ValueError, match="sdf_res must be >= 1"):
        p.export(out_dir=tmp_path, backend="sdf", sdf_res=0)


def test_cli_backend_and_sdf_res_forwarding(monkeypatch: pytest.MonkeyPatch) -> None:
    """pyboxbuilder.run parses --backend and --sdf-res and forwards them to export()/show()."""
    from pyboxbuilder.run import _parser, run

    args = _parser("Demo").parse_args(["--export", "--backend", "sdf", "--sdf-res", "6"])
    assert args.backend == "sdf"
    assert args.sdf_res == 6

    calls: list[tuple[str, dict[str, Any]]] = []

    class DummyProject:
        name = "Demo"
        piece_bounds: tuple[Any, ...] = ()

        def export(self, out_dir: Any = None, **kwargs: Any) -> Any:
            calls.append(("export", {"out_dir": out_dir, **kwargs}))
            return type("R", (), {"written": (), "skipped": (), "total_files": 0})()

        def show(self, **kwargs: Any) -> None:
            calls.append(("show", kwargs))

    run(DummyProject(), argv=["--export", "--backend", "sdf", "--sdf-res", "6"])  # type: ignore[arg-type]
    assert calls[-1][0] == "export"
    assert calls[-1][1]["backend"] == "sdf"
    assert calls[-1][1]["sdf_res"] == 6

    run(DummyProject(), argv=["--backend", "sdf", "--sdf-res", "4"])  # type: ignore[arg-type]
    assert calls[-1][0] == "show"
    assert calls[-1][1]["backend"] == "sdf"
    assert calls[-1][1]["sdf_res"] == 4


def test_interactive_box_and_card_box_sdf_backend() -> None:
    """Interactive Box() and CardBox() support backend='sdf' and sdf_res."""
    solid = Box(box_type="sliding", width=60, length=50, height=24, backend="sdf", sdf_res=4)
    assert type(solid).__name__ == "SdfSolid"
    assert solid.res == 4

    card_solid = CardBox(count=40, show_lid=False, backend="sdf", sdf_res=6)
    assert type(card_solid).__name__ == "SdfSolid"
    assert card_solid.res == 6


def test_extrude_region_with_hole_on_sdf() -> None:
    """extrude_region handles a Region containing holes cleanly on the SDF backend."""
    from pybosl2 import Path2D, Region

    from pyboxbuilder.compartments.element import extrude_region

    outer = Path2D([[0, 0], [20, 0], [20, 20], [0, 20]], closed=True)
    hole = Path2D([[5, 5], [5, 15], [15, 15], [15, 5]], closed=True)
    reg = Region([outer, hole])

    with pybosl2.use_backend("sdf"):
        solid = extrude_region(reg, 4.0)
        assert type(solid).__name__ == "SdfSolid"


def test_export_3mf_meshes_sdf_solids_via_to_csg(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """_export_3mf converts each SdfSolid via .to_csg() before passing .shape to openscad.export."""
    from pybosl2.shapes3d.base import CsgSolid

    from pyboxbuilder.export import exporter as exp_mod

    exported_shapes: list[Any] = []

    class FakeOpenSCAD:
        @staticmethod
        def export(shape: Any, out_path: str) -> None:
            exported_shapes.append(shape)
            Path(out_path).write_bytes(b"fake-3mf")

    monkeypatch.setattr(exp_mod, "require", lambda _name, _why: FakeOpenSCAD)

    csg_cube = pybosl2.cube([10, 10, 10])
    assert isinstance(csg_cube, CsgSolid)

    class FakeSdfSolid:
        def __init__(self, csg: CsgSolid) -> None:
            self._csg = csg
            self.to_csg_calls = 0

        def to_csg(self) -> CsgSolid:
            self.to_csg_calls += 1
            return self._csg

    s1 = FakeSdfSolid(csg_cube)
    s2 = FakeSdfSolid(csg_cube.translate([15, 0, 0]))
    out = tmp_path / "out.3mf"
    assert exp_mod._export_3mf([s1, s2], out) is True  # type: ignore[list-item]
    assert s1.to_csg_calls == 1
    assert s2.to_csg_calls == 1
    assert len(exported_shapes) == 1
    assert out.exists()


def test_pybox_cli_backend_and_sdf_res_args() -> None:
    """pybox export CLI accepts --backend and --sdf-res."""
    from pyboxbuilder.cli import build_parser

    args = build_parser().parse_args(
        ["export", "--all", "--backend", "sdf", "--sdf-res", "6"]
    )
    assert args.backend == "sdf"
    assert args.sdf_res == 6


def test_all_examples_configure_sdf_export_with_csg_packing() -> None:
    """Every example in boxes/ packs in CSG (backend=None) and exports in SDF."""
    from pyboxbuilder.cli import find_examples, load_project

    examples = list(find_examples(Path("boxes")))
    assert len(examples) >= 39
    for script in examples:
        proj = load_project(script)
        assert proj.backend is None, f"{script} should keep packing/preview on CSG"
        assert proj.export_backend == "sdf", f"{script} should export using SDF"
        assert proj.sdf_res == 6, f"{script} should set sdf_res=6"


def test_export_releases_sdf_mesh_caches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """GeometryPipeline.export() clears _mesh_cache/_baked_cache after writing each piece."""
    from pyboxbuilder.export.exporter import BoxExporter

    seen_solids: list[Any] = []

    def fake_write_piece(
        self: BoxExporter,
        label: str,
        part: str,
        mode: str,
        solid: Any = None,
        inserts: Any = None,
        size: Any = None,
        fingerprint: str = "",
        force: bool = False,
        geometry_check: bool = True,
    ) -> None:
        if solid is not None:
            solid._mesh_cache = object()
            solid._baked_cache = object()
            seen_solids.append(solid)
        self.state.written.append(f"{self.game}/{mode}/{label}_{part}.3mf")

    monkeypatch.setattr(BoxExporter, "write_piece", fake_write_piece)

    p = Project("ReleaseCaches", export_backend="sdf", sdf_res=3)
    p.box(BoxType.NO_LID, "Tray", size=(50.0, 40.0, 20.0))
    p.export(out_dir=tmp_path, force=True)
    assert seen_solids
    for s in seen_solids:
        assert s._mesh_cache is None
        assert s._baked_cache is None


def test_voronoi_lid_builds_cleanly_on_sdf() -> None:
    """Pure-Python clipped Voronoi lid builds SdfSolid cleanly."""
    with pybosl2.use_backend("sdf"):
        p = Project("VoronoiSdf")
        p.box(
            BoxType.SLIDING,
            "B",
            size=(60.0, 80.0, 25.0),
            lid=LidBuilder(pattern=PatternBuilder(PatternType.VORONOI)),
        )
        lid_piece = next(pc for pc in p.build().pieces if pc.kind == "lid")
        dec, _ = p._decorated_lid(lid_piece, "single")
        assert dec is not None
        assert type(dec).__name__ == "SdfSolid"


def test_sdf_octree_cap_and_thin_wall_guard(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Large trays cap SDF res to <= 1024 octree extent; too-thin walls raise ValueError."""
    from pyboxbuilder.export.exporter import BoxExporter

    seen_res: list[int] = []

    def fake_write_piece(
        self: BoxExporter,
        label: str,
        part: str,
        mode: str,
        solid: Any = None,
        inserts: Any = None,
        size: Any = None,
        fingerprint: str = "",
        force: bool = False,
        geometry_check: bool = True,
    ) -> None:
        if hasattr(solid, "res"):
            seen_res.append(solid.res)
        self.state.written.append(f"{self.game}/{mode}/{label}_{part}.3mf")

    monkeypatch.setattr(BoxExporter, "write_piece", fake_write_piece)

    # 250 mm box with sdf_res=6 caps to 1024 // 250 == 4 (1.6mm floor * 4 = 6.4 >= 4.0 -> OK)
    big = Project("BigTrayCap", export_backend="sdf", sdf_res=6)
    big.box(BoxType.NO_LID, "Big", size=(250.0, 100.0, 40.0))
    big.export(out_dir=tmp_path, force=True)
    assert seen_res == [4, 4]

    # Small 50 mm token box with sdf_res=6 automatically boosts to SDF_MAX_AUTO_RES (12)
    seen_res.clear()
    small = Project("SmallBoost", export_backend="sdf", sdf_res=6)
    small.box(BoxType.NO_LID, "Tokens", size=(50.0, 40.0, 20.0))
    small.export(out_dir=tmp_path, force=True)
    assert seen_res == [12, 12]

    # Medium 100 mm box with sdf_res=6 boosts to 1024 // 100 == 10
    seen_res.clear()
    med = Project("MedBoost", export_backend="sdf", sdf_res=6)
    med.box(BoxType.NO_LID, "Deck", size=(100.0, 70.0, 30.0))
    med.export(out_dir=tmp_path, force=True)
    assert seen_res == [10, 10]

    # Too-coarse res for a 1.6 mm floor (1.6 * 2 = 3.2 < 4.0 voxels) raises ValueError
    coarse = Project("CoarseErr", wall_thickness=2.0, floor_thickness=1.6, export_backend="sdf", sdf_res=2)
    coarse.box(BoxType.NO_LID, "Tray", size=(60.0, 50.0, 20.0))
    with pytest.raises(ValueError, match="too thin for SDF export"):
        coarse.export(out_dir=tmp_path, force=True)

    # Huge box + thin 1.0 mm floor (capped to res=2 -> 2.0 < 4.0 voxels) raises ValueError
    thin_big = Project("ThinBigErr", wall_thickness=1.0, floor_thickness=1.0, export_backend="sdf", sdf_res=6)
    thin_big.box(BoxType.NO_LID, "HugeThin", size=(350.0, 100.0, 40.0))
    with pytest.raises(ValueError, match="too thin for SDF export"):
        thin_big.export(out_dir=tmp_path, force=True)
