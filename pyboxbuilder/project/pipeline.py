# SPDX-License-Identifier: Apache-2.0
"""GeometryPipeline — executes CSG construction, previewing, and export (FR-093)."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from functools import cache, partial
from pathlib import Path
from typing import TYPE_CHECKING, Any

from pyboxbuilder.enums import BoxType, CatchType
from pyboxbuilder.project.piece import Build, Piece, ResolvedBox

if TYPE_CHECKING:
    from pybosl2 import Color
    from pybosl2.shapes3d import Bosl2Solid

    from pyboxbuilder.builders._base import BoxBuilder
    from pyboxbuilder.export.exporter import BoxExporter
    from pyboxbuilder.export.result import ExportResult
    from pyboxbuilder.packing.layout import Placement
    from pyboxbuilder.preview import PreviewPiece
    from pyboxbuilder.project.compiler import LayoutCompiler
    from pyboxbuilder.project.manifest import ProjectManifest

STANDALONE_GAP_MM = 10.0
"""Gap left between standalone boxes when they are lined up for a preview."""

_VALID_BACKENDS = frozenset({"csg", "sdf"})

SDF_MAX_OCTREE_EXTENT = 1024
"""Maximum ``max_dim * res`` before capping SDF resolution to avoid libfive's 2048 octree cliff."""

SDF_MAX_AUTO_RES = 12
"""Upper bound when automatically boosting SDF resolution on small boxes (<= ~170 mm)."""

SDF_AUTO_BOOST_THRESHOLD = 6
"""Requested ``sdf_res`` at or above which small boxes automatically boost up to ``SDF_MAX_AUTO_RES``."""

SDF_MIN_WALL_VOXELS = 4.0
"""Minimum voxels across the thinnest wall or floor for safe SDF meshing without dropouts."""


def _normalize_backend(backend: str | None) -> str | None:
    """Validate and normalize a geometry backend name (``"csg"`` or ``"sdf"``)."""
    if backend is None:
        return None
    norm = backend.strip().lower()
    if norm not in _VALID_BACKENDS:
        raise ValueError(
            f"Unsupported geometry backend {backend!r}; expected 'csg' or 'sdf'."
        )
    return norm


def _validate_sdf_res(sdf_res: int | None) -> int | None:
    """Validate optional SDF marching-cubes resolution."""
    if sdf_res is None:
        return None
    res = int(sdf_res)
    if res < 1:
        raise ValueError(f"sdf_res must be >= 1; got {sdf_res}")
    return res


@contextmanager
def _use_geometry_backend(backend: str | None) -> Iterator[None]:
    """Activate ``pybosl2`` backend *backend* (``"csg"`` or ``"sdf"``) when set."""
    norm = _normalize_backend(backend)
    if norm is None:
        yield
        return
    import pybosl2

    with pybosl2.use_backend(norm):
        yield


def _apply_sdf_res(solid: Any, sdf_res: int | None) -> None:
    """Set SDF meshing resolution ``solid.res`` when the solid supports it."""
    if sdf_res is None or solid is None:
        return
    if hasattr(solid, "res"):
        solid.res = sdf_res


def _release_sdf_caches(solids: Iterable[Any]) -> None:
    """Drop cached libfive frep/polyhedron meshes so multi-piece exports stay low-memory."""
    for obj in solids:
        if obj is None:
            continue
        if hasattr(obj, "_mesh_cache"):
            obj._mesh_cache = None
        if hasattr(obj, "_baked_cache"):
            obj._baked_cache = None


def _resolve_piece_sdf_res(
    manifest: ProjectManifest,
    piece: Piece,
    requested_res: int | None,
) -> int | None:
    """Compute effective SDF resolution for *piece* and error if walls are too thin.

    Caps *requested_res* so ``max(piece.size) * res <= SDF_MAX_OCTREE_EXTENT``
    (avoiding libfive's 1024 -> 2048 octree memory cliff on large trays), then
    verifies that the thinnest wall or floor spans at least ``SDF_MIN_WALL_VOXELS``
    voxels. Raises ``ValueError`` when a piece is too thin to mesh cleanly.
    """
    eff_res = requested_res
    max_dim = max(piece.size) if piece.size else 0.0
    if max_dim > 0.0:
        octree_cap = max(1, int(SDF_MAX_OCTREE_EXTENT // max_dim))
        if eff_res is None:
            eff_res = min(SDF_MAX_AUTO_RES, octree_cap)
        elif eff_res >= SDF_AUTO_BOOST_THRESHOLD:
            # Small boxes have ample octree headroom below 1024: boost up to
            # SDF_MAX_AUTO_RES so small token/card boxes get ultra-crisp fillets,
            # while large trays still cap at octree_cap.
            eff_res = min(max(eff_res, SDF_MAX_AUTO_RES), octree_cap)
        else:
            eff_res = min(eff_res, octree_cap)

    check_res = eff_res if eff_res is not None else 10
    builder = piece.builder
    wall_t = (
        getattr(builder, "wall_thickness", None) if builder is not None else None
    ) or manifest.wall_thickness
    floor_t = (
        getattr(builder, "floor_thickness", None) if builder is not None else None
    ) or manifest.floor_thickness
    min_t = min(float(wall_t), float(floor_t))
    voxels = min_t * check_res
    if voxels < SDF_MIN_WALL_VOXELS - 1e-9:
        voxel_mm = 1.0 / check_res
        raise ValueError(
            f"Piece '{piece.label}' has a {min_t:g} mm wall/floor, which is too thin "
            f"for SDF export at effective res={check_res} ({voxel_mm:.2f} mm/voxel; "
            f"needs >= {SDF_MIN_WALL_VOXELS:g} voxels, got {voxels:.1f}). "
            "Increase wall/floor thickness, raise --sdf-res, or export with --backend csg."
        )
    return eff_res


class GeometryPipeline:
    """Executes CSG construction, lid decoration, previewing, and 3MF exporting (FR-093)."""

    def __init__(self) -> None:
        self._resolved_cache: dict[tuple[Any, ...], ResolvedBox] = {}

    def build(
        self,
        manifest: ProjectManifest,
        compiler: LayoutCompiler | None = None,
        build_box_solids_fn: Any = None,
    ) -> Build:
        """Resolve the layout and describe every piece of this project.

        The one build path. Previewing renders what this returns and export writes it.
        """
        from pyboxbuilder.project.compiler import LayoutCompiler

        self._resolved_cache.clear()
        comp = compiler or LayoutCompiler()
        comp.resolve_shared_compartments(manifest)

        pieces: list[Piece] = []

        if manifest.game_box_size is None:
            # Standalone: nothing is packed, so line the boxes up side by side
            # for a preview (unless explicit positions are given). There are no layers and no spacers.
            from pyboxbuilder.packing.layout import Placement

            x = 0.0
            standalone_placements: list[Placement] = []
            for builder in manifest.boxes:
                size = comp.standalone_size(manifest, builder)
                at = builder.position if builder.position is not None else (x, 0.0, 0.0)
                standalone_placements.append(
                    Placement(label=builder.label, size=size, position=at)
                )
                if builder.position is None:
                    x += size[0] + STANDALONE_GAP_MM

            comp._apply_stacking_order_configs(manifest, standalone_placements)

            for builder, placement in zip(
                manifest.boxes, standalone_placements, strict=True
            ):
                pieces.extend(
                    self._box_pieces(
                        manifest,
                        builder,
                        placement.position,
                        build_box_solids_fn=build_box_solids_fn,
                    )
                )
            return Build(pieces=tuple(pieces))

        packing = comp.resolve_final_layout(manifest)
        placements_by_label = {p.label: p for p in packing.placements}

        for builder in manifest.boxes:
            pl = placements_by_label.get(builder.label)
            at = pl.position if pl is not None else (builder.position or (0.0, 0.0, 0.0))
            rot = pl.rotation if pl is not None else False
            pack_rot = pl.pack_rotation if pl is not None else builder.pack_rotation
            pieces.extend(
                self._box_pieces(
                    manifest,
                    builder,
                    at,
                    rotation=rot,
                    pack_rotation=pack_rot,
                    build_box_solids_fn=build_box_solids_fn,
                )
            )

        spacers = comp.spacer_placements(manifest, packing) if manifest.generate_spacers else []
        packing.spacer_placements = spacers

        for spacer in spacers:
            pieces.append(
                Piece(
                    label=spacer.label,
                    kind="spacer",
                    size=spacer.size,
                    position=spacer.position,
                    _build=cache(partial(self._build_spacer_solid, manifest, spacer)),
                )
            )

        return Build(pieces=tuple(pieces), packing=packing)

    def _box_pieces(
        self,
        manifest: ProjectManifest,
        builder: BoxBuilder,
        at: tuple[float, float, float],
        rotation: bool = False,
        pack_rotation: tuple[float, float, float] | None = None,
        build_box_solids_fn: Any = None,
    ) -> list[Piece]:
        """Return the body and lid pieces for one box, at the position it packs to."""
        size = builder.final_size
        assert size is not None
        # Validate now, build later: pre-CSG validation runs here eagerly (FR-092),
        # and the ResolvedBox is cached so _build_box_solids never repeats the work.
        self._resolve_box(manifest, builder)
        build_fn = build_box_solids_fn or partial(self._build_box_solids, manifest)

        @cache
        def _build_for_backend(_backend: str) -> Any:
            return build_fn(builder)

        def build_once() -> Any:
            from pybosl2._backend import current_backend

            return _build_for_backend(current_backend())

        pieces = [
            Piece(
                label=builder.label,
                kind="body",
                size=size,
                position=at,
                builder=builder,
                _build=lambda: build_once()[0],
                _build_inserts=lambda: build_once()[3],
                rotation=rotation,
                pack_rotation=pack_rotation,
            )
        ]
        if self._has_lid(builder):
            pieces.append(
                Piece(
                    label=builder.label,
                    kind="lid",
                    size=size,
                    position=at,
                    builder=builder,
                    _build=lambda: build_once()[1],
                    rotation=rotation,
                    pack_rotation=pack_rotation,
                )
            )
        return pieces

    @staticmethod
    def _has_lid(builder: BoxBuilder) -> bool:
        """Return True when this box type produces a lid file at all."""
        from pyboxbuilder.box.registry import LIDLESS_BOX_TYPES

        return builder.box_type not in LIDLESS_BOX_TYPES

    def _resolve_box(
        self, manifest: ProjectManifest, builder: BoxBuilder
    ) -> ResolvedBox:
        """Everything about a box that is decided before any geometry is cut."""
        size = builder.final_size
        assert size is not None
        cache_k = (
            id(manifest),
            id(builder),
            builder.label,
            size,
            tuple(id(c) for c in builder.compartments),
            tuple(id(fh) for fh in builder.finger_holes),
            builder.auto_finger_holes,
            builder.stackable_top,
            builder.stackable_bottom,
            id(builder.lid),
        )
        cached = self._resolved_cache.get(cache_k)
        if cached is not None and cached.builder is builder:
            return cached

        from pyboxbuilder.box.registry import BOX_IMPL_REGISTRY
        from pyboxbuilder.box.spec import build_spec
        from pyboxbuilder.box.validation import GeometryValidator
        from pyboxbuilder.compartments.builder import infer_ratio_tracks
        from pyboxbuilder.compartments.layout import (
            WALL_SPACING_MM,
            center_compartment_placements,
            layout_compartments,
        )
        from pyboxbuilder.compartments.sizing import RowItem, distribute_row_width, rows_from_placements
        from pyboxbuilder.project.compiler import LayoutCompiler

        LayoutCompiler.check_ratios(builder)
        spec = build_spec(manifest, builder, size)

        # Pre-CSG physical invariant validation (FR-092 / SC-092)
        GeometryValidator.validate(spec)

        box_cls = BOX_IMPL_REGISTRY.get(builder.box_type)
        box = box_cls() if box_cls is not None else None
        if box is not None:
            spec = spec.with_wall_tops(box)
            interior = box.interior(spec)
        else:
            interior = spec.interior()

        siblings = len([cb for cb in builder.compartments if cb.position is None])
        x_tracks, y_tracks = infer_ratio_tracks(builder.compartments)
        comp_data = [
            cb.resolved(
                interior.width,
                interior.length,
                interior.height,
                max(1, siblings),
                x_tracks=x_tracks,
                y_tracks=y_tracks,
            )
            for cb in builder.compartments
        ]

        comp_layout = None
        if comp_data:
            no_rotate_labels = {
                cb.label
                for cb in builder.compartments
                if cb.no_rotate or cb.derives_size
            }
            preserve_order = all(
                cb.derives_size for cb in builder.compartments if cb.position is None
            )
            comp_layout = layout_compartments(
                interior,
                comp_data,
                no_rotate_labels=no_rotate_labels,
                preserve_order=preserve_order,
                center=False,
            )
            if comp_layout.overflow:
                raise ValueError(
                    f"Compartments do not fit in box '{builder.label}' "
                    f"interior ({interior.width}x{interior.length})"
                )

            # Expand growable compartments proportionally across row slack (FR-004)
            by_comp_label = {cb.label: cb for cb in builder.compartments}
            if any(cb.growable for cb in builder.compartments) and len(comp_layout.placements) > 1:
                pl_map = {pl.label: pl for pl in comp_layout.placements}
                for row_labels in rows_from_placements(comp_layout.placements, gap=WALL_SPACING_MM):
                    if not any(
                        by_comp_label[lbl].growable and by_comp_label[lbl].position is None
                        for lbl in row_labels
                    ):
                        continue
                    row_items = [
                        RowItem(
                            label=lbl,
                            width=pl_map[lbl].size[0],
                            length=pl_map[lbl].size[1],
                            growable=(by_comp_label[lbl].growable and by_comp_label[lbl].position is None),
                        )
                        for lbl in row_labels
                    ]
                    distributed = distribute_row_width(row_items, interior.width, gap=WALL_SPACING_MM)
                    x_cur = interior.origin_x + WALL_SPACING_MM
                    for lbl, new_w, new_l in distributed:
                        pl = pl_map[lbl]
                        pl.size = (new_w, new_l)
                        pl.position = (x_cur, pl.position[1])
                        x_cur += new_w + WALL_SPACING_MM

            if not any(cb.position is not None for cb in builder.compartments):
                growable_labels = frozenset(
                    cb.label
                    for cb in builder.compartments
                    if cb.growable and cb.position is None
                )
                center_compartment_placements(
                    comp_layout.placements,
                    interior,
                    wall_spacing=WALL_SPACING_MM,
                    skip_x_labels=growable_labels,
                )

        resolved = ResolvedBox(
            builder=builder,
            box=box,
            spec=spec,
            interior=interior,
            compartments=comp_layout,
        )
        self._resolved_cache[cache_k] = resolved
        return resolved

    def _build_box_solids(
        self, manifest: ProjectManifest, builder: BoxBuilder
    ) -> tuple[
        Bosl2Solid | None,
        Bosl2Solid | None,
        tuple[float, float, float],
        list[tuple[Any, Any]],
    ]:
        """Build a box's body and lid geometry."""
        resolved = self._resolve_box(manifest, builder)
        size = builder.final_size
        assert size is not None
        box, spec = resolved.box, resolved.spec
        if box is None:
            return None, None, size, []

        body = box.build_body(spec)
        lid = box.build_lid(spec)

        if lid is not None:
            from pyboxbuilder.rounding import lid_rounding, round_edges

            lid = round_edges(
                lid, list(size), lid_rounding(spec), box.lid_rounded_edges(spec)
            )

        if resolved.compartments is not None and body is not None:
            from pyboxbuilder.box.features import hinge_intrusion, magnetic_hinge_catch
            from pyboxbuilder.box.types.cap_path import CapPathBox
            from pyboxbuilder.box.types.clamshell import ClamshellBox
            from pyboxbuilder.box.types.dice_tray import DiceTrayBox
            from pyboxbuilder.box.types.filament_hinge import FilamentHingeBox
            from pyboxbuilder.box.types.inset_hinge import InsetHingeBox
            from pyboxbuilder.box.types.magnetic_hinge import MagneticHingeBox
            from pyboxbuilder.box.types.sleeve_drawer import SleeveDrawerBox
            from pyboxbuilder.box.types.sliding_catch import SlidingCatchBox
            from pyboxbuilder.box.types.sliding_hinge import SlidingHingeBox
            from pyboxbuilder.box.types.slipover_path import SlipoverPathBox
            from pyboxbuilder.compartments.carve import build_contents, build_inserts

            hinge_solid = None
            if isinstance(box, (FilamentHingeBox, SlidingHingeBox, ClamshellBox)):
                hinge_solid = hinge_intrusion(box._body_spec(resolved.spec), spec.filament_diameter)
            elif isinstance(box, MagneticHingeBox):
                hinge_solid = hinge_intrusion(resolved.spec, spec.filament_diameter)
                front_catch = magnetic_hinge_catch(spec)
                if front_catch.body is not None:
                    hinge_solid = hinge_solid | front_catch.body

            suppress_scoops = False
            if isinstance(
                box,
                (
                    CapPathBox,
                    DiceTrayBox,
                    SlipoverPathBox,
                    SlidingCatchBox,
                    SleeveDrawerBox,
                    MagneticHingeBox,
                    InsetHingeBox,
                ),
            ) or (
                isinstance(box, (FilamentHingeBox, SlidingHingeBox, ClamshellBox))
                and spec.resolved_catch_type(CatchType.WEDGE) != CatchType.NONE
            ):
                suppress_scoops = True

            contents = build_contents(
                resolved.compartments.placements,
                resolved.interior,
                {cb.label: cb for cb in builder.compartments},
                top_z=size[2],
                default_side=box.preferred_scoop_side(spec),
                wall_tops=spec.wall_tops,
                mask=box.interior_mask(spec),
                hinge_intrusion=hinge_solid,
                suppress_scoops=suppress_scoops,
            )
            if contents is not None:
                body = body - contents

            inserts = build_inserts(resolved.compartments.placements, resolved.interior)
        else:
            inserts = []

        return body, lid, size, inserts

    def _build_spacer_solid(
        self, manifest: ProjectManifest, spacer: Placement
    ) -> Bosl2Solid | None:
        """Build one spacer tray's geometry in its own local frame."""
        from pyboxbuilder.box.registry import BOX_IMPL_REGISTRY
        from pyboxbuilder.box.spec import BoxSpec

        box_type = BoxType.PATH if spacer.path else BoxType.NO_LID
        spacer_cls = BOX_IMPL_REGISTRY.get(box_type)
        if spacer_cls is None:
            raise LookupError(
                f"spacer {spacer.label} needs a {box_type.value} box and the "
                "registry has none, so it would be left out of the export."
            )
        spec = BoxSpec(
            label=spacer.label,
            width=spacer.size[0],
            length=spacer.size[1],
            height=spacer.size[2],
            wall_thickness=manifest.wall_thickness,
            floor_thickness=manifest.floor_thickness,
            lid_thickness=0.0,
            path=tuple(spacer.path or ()),
            rounding=manifest.rounding,
            rim_free=True,
            auto_finger_holes=True,
        )
        return spacer_cls().build_body(spec)

    def _decorated_lid(
        self, manifest: ProjectManifest, piece: Piece, mode: str
    ) -> tuple[Any | None, list[Bosl2Solid] | None]:
        """One lid as it prints in a colour mode."""
        from pyboxbuilder.lid.decorate import decorate_lid

        builder = piece.builder
        if piece.solid is None or builder is None:
            return piece.solid, None
        lid_builder = builder.lid
        if lid_builder is None:
            from pyboxbuilder.enums import BoxType

            if getattr(builder, "box_type", None) == BoxType.SLEEVE_DRAWER:
                return piece.solid, None

            from pyboxbuilder.enums import PatternType
            from pyboxbuilder.lid.builder import LidBuilder, PatternBuilder

            lid_builder = LidBuilder(pattern=PatternBuilder(PatternType.HEX))
        raw_path = getattr(builder, "path", None)
        path = raw_path if (raw_path is not None and len(raw_path) >= 3) else None
        lid_top_z = builder.final_size[2] if builder.final_size is not None else None
        from pyboxbuilder.enums import StackableMode, StackableShape

        face_size = (
            (builder.final_size[0], builder.final_size[1])
            if builder.final_size is not None
            and getattr(builder, "stackable_top", True)
            and (
                getattr(builder, "stackable", None) == StackableMode.PATTERN
                or getattr(builder, "stackable_shape", None) == StackableShape.PATTERN
            )
            else None
        )
        decorated = decorate_lid(
            piece.solid,
            lid_builder,
            builder.lid_thickness or manifest.lid_thickness,
            mode,
            body_color=builder.color,
            reserved=self._lid_keepouts(manifest, builder),
            path=path,
            top_z=lid_top_z,
            face_size=face_size,
        )
        return decorated.solid, decorated.inserts or None

    def _lid_keepouts(
        self, manifest: ProjectManifest, builder: BoxBuilder
    ) -> list[tuple[float, float, float]]:
        """Patches of a box's lid its own type needs left solid."""
        from pyboxbuilder.box.registry import BOX_IMPL_REGISTRY
        from pyboxbuilder.box.spec import build_spec

        box_cls = BOX_IMPL_REGISTRY.get(builder.box_type)
        if box_cls is None or builder.final_size is None:
            return []
        return box_cls().lid_keepouts(build_spec(manifest, builder, builder.final_size))

    def _selected(
        self, manifest: ProjectManifest, only: str | Iterable[str] | None
    ) -> set[str] | None:
        """Which box labels a caller asked for, checked against the project."""
        if only is None:
            return None
        wanted = {only} if isinstance(only, str) else set(only)

        known = {b.label for b in manifest.boxes}
        unknown = sorted(wanted - known)
        if unknown:
            raise ValueError(
                f"Project '{manifest.name}' has no box(es) named "
                f"{', '.join(unknown)}. It has: {', '.join(sorted(known))}"
            )
        return wanted

    def preview_pieces(
        self,
        manifest: ProjectManifest,
        compiler: LayoutCompiler | None = None,
        show_lids: bool = False,
        remove_layers: int = 0,
        only: str | Iterable[str] | None = None,
        lids_only: bool = False,
        build_box_solids_fn: Any = None,
        decorated_lid_fn: Any = None,
    ) -> list[PreviewPiece]:
        """Build the list of separately-coloured solids show renders."""
        from pyboxbuilder.preview import (
            PreviewPiece,
            lid_color,
            remove_top_layers,
            spacer_color,
            stable_color,
        )

        if remove_layers < 0:
            raise ValueError(f"remove_layers must be >= 0; got {remove_layers}")

        wanted = self._selected(manifest, only)
        show_lids = show_lids or lids_only

        build = self.build(
            manifest, compiler, build_box_solids_fn=build_box_solids_fn
        )
        bodies_and_spacers = build.of_kind("body", "spacer")
        kept = {p.label for p in remove_top_layers(bodies_and_spacers, remove_layers)}
        if wanted is not None:
            kept &= wanted

        def colour_for(piece: Piece) -> Color:
            if piece.is_spacer:
                return spacer_color(piece.label)
            declared = getattr(piece.builder, "color", None)
            return declared if declared is not None else stable_color(piece.label)

        out: list[PreviewPiece] = []
        for piece in build.pieces:
            if piece.label not in kept:
                continue
            if piece.kind == "lid" and not show_lids:
                continue
            if piece.kind != "lid" and lids_only:
                continue
            if piece.solid is None:
                continue

            solid, inserts = piece.solid, None
            if piece.kind == "lid":
                dec_fn = decorated_lid_fn or partial(self._decorated_lid, manifest)
                decorated, inserts = dec_fn(piece, "mmu")
                solid = decorated or solid

            colour = colour_for(piece)
            if piece.kind == "lid":
                colour = lid_color(colour)

            def _place_in_container(s: Bosl2Solid, pc: Piece) -> Bosl2Solid:
                if pc.pack_rotation is not None:
                    from pyboxbuilder.packing.layout import rotate_box_bounds

                    _, shift = rotate_box_bounds(pc.size, pc.pack_rotation)
                    s = s.rotate(list(pc.pack_rotation)).translate(list(shift))
                elif pc.rotation:
                    s = s.rotate([0.0, 0.0, 90.0]).translate([pc.size[1], 0.0, 0.0])
                return s.translate(list(pc.position))

            out.append(
                PreviewPiece(
                    piece.label, _place_in_container(solid, piece), colour, piece.kind
                )
            )

            for insert in inserts or ():
                out.append(
                    PreviewPiece(
                        piece.label,
                        _place_in_container(insert.solid, piece),
                        insert.color if insert.color is not None else colour,
                        "lid",
                    )
                )

            for solid_insert, color in piece.inserts:
                out.append(
                    PreviewPiece(
                        piece.label,
                        _place_in_container(solid_insert, piece),
                        color,
                        "body",
                    )
                )
        return out

    def show(
        self,
        manifest: ProjectManifest,
        compiler: LayoutCompiler | None = None,
        show_lids: bool = False,
        remove_layers: int = 0,
        only: str | Iterable[str] | None = None,
        lids_only: bool = False,
        fn: int | None = None,
        fa: float | None = None,
        fs: float | None = None,
        backend: str | None = None,
        sdf_res: int | None = None,
    ) -> None:
        """Preview the packed box layout interactively."""
        from pyboxbuilder.precision import use

        eff_backend = _normalize_backend(
            backend if backend is not None else manifest.backend
        )
        eff_res = _validate_sdf_res(
            sdf_res if sdf_res is not None else manifest.sdf_res
        )

        with use(fn=fn, fa=fa, fs=fs), _use_geometry_backend(eff_backend):
            pieces = self.preview_pieces(
                manifest,
                compiler=compiler,
                show_lids=show_lids,
                remove_layers=remove_layers,
                only=only,
                lids_only=lids_only,
            )

        for piece in pieces:
            solid = piece.solid
            if piece.color is not None:
                solid = solid.color(piece.color)
            _apply_sdf_res(solid, eff_res)
            solid.show()

    def export(
        self,
        manifest: ProjectManifest,
        compiler: LayoutCompiler | None = None,
        out_dir: str | Path = ".",
        fn: int | None = None,
        fa: float | None = None,
        fs: float | None = None,
        only: str | Iterable[str] | None = None,
        force: bool = False,
        build_box_solids_fn: Any = None,
        decorated_lid_fn: Any = None,
        fingerprint_fn: Any = None,
        backend: str | None = None,
        sdf_res: int | None = None,
    ) -> ExportResult:
        """Write every piece of this project, and the layout PDF."""
        from pyboxbuilder.export.exporter import BoxExporter
        from pyboxbuilder.export.result import ExportResult
        from pyboxbuilder.precision import export_facets, use

        eff_backend = _normalize_backend(
            backend
            if backend is not None
            else (
                manifest.export_backend
                if manifest.export_backend is not None
                else manifest.backend
            )
        )
        eff_res = _validate_sdf_res(
            sdf_res if sdf_res is not None else manifest.sdf_res
        )

        with use(fn=export_facets() if fn is None else fn, fa=fa, fs=fs):
            # Packing and layout resolution run on pure Python / CSG regardless
            # of export_backend; individual piece solids are built lazily below
            # under eff_backend (so packing stays fast while export uses SDF).
            build = self.build(
                manifest, compiler, build_box_solids_fn=build_box_solids_fn
            )
            wanted = self._selected(manifest, only)

            exporter = BoxExporter(out_dir, manifest.name)
            if wanted is None:
                exporter.delete_stale(
                    "spacer_", {p.label for p in build.of_kind("spacer")}
                )

            for piece in build.pieces:
                if wanted is not None and piece.label not in wanted:
                    continue
                # Thin lids with fine 2-D patterns/text/SVGs export razor-sharp in CSG
                # while box bodies and spacers get smooth SDF geometry.
                piece_backend = (
                    "csg"
                    if (eff_backend == "sdf" and piece.kind == "lid")
                    else eff_backend
                )
                piece_res = (
                    _resolve_piece_sdf_res(manifest, piece, eff_res)
                    if piece_backend == "sdf"
                    else None
                )
                built_for_piece: list[Any] = []
                for mode in ("mmu", "single"):
                    fp_fn = fingerprint_fn or partial(self._fingerprint, manifest)
                    fingerprint = fp_fn(piece, mode)
                    if piece_backend == "sdf":
                        suffix = f":sdf:{piece_res}" if piece_res is not None else ":sdf"
                        fingerprint = f"{fingerprint}{suffix}"
                    part = "body" if piece.is_spacer else piece.kind

                    if not force and exporter.is_current(
                        piece.label, part, mode, fingerprint
                    ):
                        exporter.note_unchanged(
                            piece.label, part, mode, piece.size
                        )
                        continue

                    with _use_geometry_backend(piece_backend):
                        dec_fn = decorated_lid_fn or partial(
                            self._decorated_lid, manifest
                        )
                        solid, inserts = (
                            dec_fn(piece, mode)
                            if piece.kind == "lid"
                            else (piece.solid, None)
                        )
                        parts = [x.solid for x in inserts] if inserts else None
                        if piece.kind != "lid":
                            body_inserts = piece.inserts
                            parts = (
                                [s.color(c) for s, c in body_inserts]
                                if body_inserts
                                else None
                            )
                        if piece_backend == "sdf":
                            _apply_sdf_res(solid, piece_res)
                            if parts:
                                for p_solid in parts:
                                    _apply_sdf_res(p_solid, piece_res)
                            built_for_piece.append(solid)
                            if parts:
                                built_for_piece.extend(parts)

                    geometry_check = not force
                    exporter.write_piece(
                        piece.label,
                        part,
                        mode,
                        solid,
                        parts,
                        size=piece.size,
                        fingerprint=fingerprint,
                        force=force,
                        geometry_check=geometry_check,
                    )
                if piece_backend == "sdf" and built_for_piece:
                    _release_sdf_caches(built_for_piece)

            if build.packing is not None and wanted is None:
                self._write_layout_pdf(manifest, build, out_dir, exporter)

        manifest.piece_bounds = tuple(exporter.state.bounds)
        return ExportResult(
            written=tuple(exporter.state.written),
            skipped=tuple(exporter.state.skipped),
            total_files=len(exporter.state.written) + len(exporter.state.skipped),
        )

    def _fingerprint(
        self, manifest: ProjectManifest, piece: Piece, mode: str
    ) -> str:
        """Return a hash of everything that decides this piece's geometry."""
        from pyboxbuilder.box.spec import describe
        from pyboxbuilder.packing.cache import cache_key
        from pyboxbuilder.precision import describe as describe_precision

        box = describe(piece.builder) if piece.builder is not None else None
        if box is not None:
            box.pop("position", None)
            box.pop("lid" if piece.kind == "body" else "compartments", None)

        key = cache_key({
            "kind": piece.kind,
            "label": piece.label,
            "mode": mode,
            "size": list(piece.size),
            "precision": describe_precision(),
            "project": {
                "wall_thickness": manifest.wall_thickness,
                "floor_thickness": manifest.floor_thickness,
                "lid_thickness": manifest.lid_thickness,
                "rounding": manifest.rounding,
                "inner_rounding": manifest.inner_rounding,
            },
            "box": box,
        })
        return f"sha256:{key}"

    def _delete_stale_spacers(
        self,
        manifest: ProjectManifest,
        out_dir: str | Path,
        spacer_placements: list[Placement],
    ) -> None:
        """Delete orphaned spacer 3MF files that no longer match a spacer."""
        from pyboxbuilder.export.exporter import BoxExporter

        BoxExporter(out_dir, manifest.name).delete_stale(
            "spacer_", {sp.label for sp in spacer_placements}
        )

    def _write_layout_pdf(
        self,
        manifest: ProjectManifest,
        build: Build,
        out_dir: str | Path,
        exporter: BoxExporter,
    ) -> None:
        """Generate the packing guide PDF, if the layout changed (FR-034)."""
        if not manifest.boxes or build.packing is None or manifest.game_box_size is None:
            return
        from pyboxbuilder.export.layout_pdf import (
            generate_layout_pdf,
            should_regenerate_layout,
        )

        pdf_path = Path(out_dir) / manifest.name / "layout.pdf"
        if should_regenerate_layout(build.packing, pdf_path):
            generate_layout_pdf(
                build.packing,
                pdf_path,
                manifest.name,
                manifest.game_box_size,
                box_builders=manifest.boxes,
                manifest=manifest,
                pipeline=self,
            )
            exporter.state.written.append(f"{manifest.name}/layout.pdf")
