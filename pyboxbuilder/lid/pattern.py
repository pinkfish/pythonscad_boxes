# SPDX-License-Identifier: Apache-2.0
"""Lid through-hole patterns — the shapes a lid is perforated with (FR-023).

Each member of :class:`~pyboxbuilder.enums.PatternType` draws the shape it is
named after. That is worth stating because it was not true: the catalog listed
47 members and three shapes, with a `_shape_grid_fill` that took the shape's
name as an argument and ignored it, hexagons and triangles built from cuboids,
and every tessellation wrapped in `except (ImportError, ..., Exception)` around
an import of a package that is not in this repo — so a lid asking for LEAF, or
PENROSE_TILING_5, or any of the fifteen pentagon tilings, silently came out with
square holes.

A pattern that quietly becomes a different pattern is worse than one that is
missing: the user sees a plausible lid and never learns the request was
dropped. So the catalog here is exactly what is implemented, and a member is
added when the geometry to draw it is (FR-000c).
"""

from __future__ import annotations

import math
import random
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

from pybosl2 import Color

from pyboxbuilder.enums import PatternType
from pyboxbuilder.precision import kwargs as precision_kwargs

if TYPE_CHECKING:
    from pybosl2.shapes2d.base import Bosl2Shape2D
    from pybosl2.shapes3d import Bosl2Solid

DEFAULT_WEB_MM = 1.6
"""Material left **between** neighbouring holes, when nothing else says.

The web is the thing to state, not the hole: it is what has to print and what
carries the lid, so it is the quantity with a right answer. Four extrusion
widths at a 0.4mm nozzle, which is stiff enough to handle a large lid by.

Sizing the hole as a *share of the cell* instead — the previous rule, 55% —
made the web scale with the pitch, so a lid asking for 11mm cells got 6.2mm
hexes separated by 5.1mm of plastic. That is not a honeycomb; it is a sheet
with holes in it, and it saves almost no filament (FR-023).
"""

MIN_WEB_MM = 0.8
"""Thinnest web worth printing — two perimeters at a 0.4mm nozzle."""

MIN_HOLE_MM = 2.0
"""Smallest hole worth cutting.

Below this the pattern reads as a rough surface rather than as openings, and a
lid whose pitch cannot hold it gets no pattern at all rather than a peppering
of pinholes.
"""

DENSE_SPACING_SHARE = 1.6
"""How much of the normal spacing a *dense* variant uses."""

DEPTH_OVERSHOOT = 1.2
"""How far a hole is over-extruded relative to the lid, so it breaks through."""

ROOT_THREE = math.sqrt(3.0)


def hole_size(spacing: float, web: float | None) -> float:
    """Return how big a hole is, given the pitch and the web between them.

    Args:
        spacing: Centre-to-centre distance between neighbouring holes, in mm.
        web: Material to leave between them; ``None`` uses
            :data:`DEFAULT_WEB_MM`.

    Returns:
        The hole's size across the flats, in mm. Zero when the pitch cannot
        hold a usable hole and the thinnest printable web at once — the caller
        then leaves the lid solid rather than perforating it uselessly.

    """
    gap = DEFAULT_WEB_MM if web is None else max(web, MIN_WEB_MM)
    size = spacing - gap
    if size < MIN_HOLE_MM:
        # Try again at the thinnest web that still prints before giving up.
        size = spacing - MIN_WEB_MM
    return size if size >= MIN_HOLE_MM else 0.0


def default_spacing(width: float, length: float) -> float:
    """Return the cell size a pattern uses when the caller names none.

    Derived from the lid rather than fixed, so the same pattern reads the same
    on a 40mm token lid and a 200mm card lid (FR-000).

    Args:
        width: Lid width in mm.
        length: Lid length in mm.

    Returns:
        The spacing in mm — an eighth of the shorter side, never below 5mm.

    """
    return max(min(width, length) / 8.0, 5.0)


MIN_DERIVED_SPACING_MM = {
    PatternType.VORONOI: 8.0,
}
"""Patterns whose derived pitch needs a higher floor than the generic one.

:func:`default_spacing` is calibrated for a hole **inscribed** in its cell, which
is what most of the catalog cuts. A Voronoi cell *tiles*, so the cell is the
hole, and the web is taken out of a cell rather than out of the gap around one.
An eighth of a small lid's shorter side leaves a cell only a few times the web,
which prints and reads as a peppering of pinholes rather than as a pattern.

Only the derived pitch is floored. A caller who asks for 5mm cells gets 5mm
cells: a named option does what it says (FR-000g).
"""


@dataclass
class PatternResult:
    """Compound or multi-material pattern geometry output.

    Attributes:
        inlays: List of (solid, color_key) where color_key is an integer palette
            index, an explicit pybosl2.Color, or None.
        holes: Optional solid of cutouts that cut completely through the lid.
    """

    inlays: list[tuple[Bosl2Solid, int | Color | None]] = field(default_factory=list)
    holes: Bosl2Solid | None = None

    @property
    def solid(self) -> Bosl2Solid | None:
        """Combined geometry of all inlays and holes."""
        res = self.holes
        for s, _ in self.inlays:
            res = s if res is None else res | s
        return res

    def translate(self, v: Sequence[float]) -> PatternResult:
        """Translate all inlay components and through-holes by vector `v`."""
        new_inlays = [(s.translate(list(v)), c) for s, c in self.inlays]
        new_holes = self.holes.translate(list(v)) if self.holes is not None else None
        return PatternResult(inlays=new_inlays, holes=new_holes)

    def __and__(self, other: Bosl2Solid) -> PatternResult:
        """Intersect every component with clipping boundary `other`."""
        new_inlays = [(s & other, c) for s, c in self.inlays]
        new_holes = (self.holes & other) if self.holes is not None else None
        return PatternResult(inlays=new_inlays, holes=new_holes)

    def __sub__(self, other: Bosl2Solid) -> PatternResult:
        """Subtract keepout solid `other` from every component."""
        new_inlays = [(s - other, c) for s, c in self.inlays]
        new_holes = (self.holes - other) if self.holes is not None else None
        return PatternResult(inlays=new_inlays, holes=new_holes)


def _is_through_inlay(key: int, through_inlay: bool | Sequence[int]) -> bool:
    """Return whether inlay part with color index `key` extends through the lid."""
    if isinstance(through_inlay, bool):
        return through_inlay
    return key in through_inlay


def build_pattern(
    width: float,
    length: float,
    thickness: float,
    pattern_type: PatternType | str,
    spacing: float | None = None,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    hole_ratio: float = 0.5,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Build the through-hole or inlaid pattern for a lid.

    Args:
        width: Width of the area to fill, in mm — the lid less its border.
        length: Length of that area, in mm.
        thickness: Pattern thickness (inlay depth or lid thickness).
        pattern_type: Which pattern. ``PatternType.NONE`` and
            ``PatternType.SOLID`` return ``None``.
        spacing: Centre-to-centre distance between holes. ``None`` derives it
            from the area (see :func:`default_spacing`).
        web: Material left between neighbouring holes. ``None`` uses
            :data:`DEFAULT_WEB_MM`.
        colors: Palette of colors for multi-color patterns.
        through_holes: When True with inlay, internal holes inside pattern
            shapes cut completely through the lid.
        hole_ratio: Ratio of inner hole to outer shape for annular shapes.
        inlay: Whether the pattern is flush-inlaid rather than through-holes.
        lid_thickness: Full thickness of the lid (for through-hole cuts).
        through_inlay: When True, colored inlays extend completely through the lid thickness.
            Can also be a sequence of color indices that extend through the lid.

    Returns:
        A solid or :class:`PatternResult`, or ``None`` when none fit.

    Raises:
        ValueError: If the pattern has no fill registered.

    """
    if isinstance(pattern_type, str):
        pattern_type = PatternType(pattern_type.lower())

    if pattern_type in (PatternType.NONE, PatternType.SOLID):
        return None

    if spacing is None:
        spacing = max(
            default_spacing(width, length),
            MIN_DERIVED_SPACING_MM.get(pattern_type, 0.0),
        )

    fill = _PATTERN_FILLS.get(pattern_type)
    if fill is None:
        available = ", ".join(sorted(p.name for p in _PATTERN_FILLS))
        raise ValueError(f"No fill registered for PatternType.{pattern_type.name}. Available: {available}")

    import inspect

    sig = inspect.signature(fill)
    kwargs: dict[str, Any] = {}
    if "colors" in sig.parameters:
        kwargs["colors"] = colors
    if "through_holes" in sig.parameters:
        kwargs["through_holes"] = through_holes
    if "hole_ratio" in sig.parameters:
        kwargs["hole_ratio"] = hole_ratio
    if "inlay" in sig.parameters:
        kwargs["inlay"] = inlay
    if "lid_thickness" in sig.parameters:
        kwargs["lid_thickness"] = lid_thickness
    if "through_inlay" in sig.parameters:
        kwargs["through_inlay"] = through_inlay

    return fill(width, length, thickness, spacing, web, **kwargs)


# ── Cell placement ────────────────────────────────────────────────────


def _grid_cells(
    width: float,
    length: float,
    spacing: float,
    stagger: bool = False,
    row_step: float | None = None,
) -> Iterator[tuple[float, float]]:
    """Centres of a lattice covering the whole area, overhanging every edge.

    The holes are **clipped to the area** by the caller, so the ones at the
    boundary come out as partial hexes and the pattern reaches the border
    exactly. Placing only whole holes instead — inset by a hole's reach — left
    up to a cell's worth of unused margin inside the border, so a lid asking
    for an 8mm border got 12mm or more of solid edge on two sides and the
    pattern looked as though it had shrunk away from it.

    **The lattice starts a full pitch before the area, not on it.** A staggered
    row is shifted half a pitch, so a lattice that began at the area's own edge
    began *inside* it on every other row: those rows left a strip of material
    along the leading edge while the trailing edge was covered twice over. One
    pitch of run-up is enough for any row's offset, whatever the stagger, and
    the extra holes cost nothing — they fall outside the area and are clipped
    away with the rest of the overhang.

    Args:
        width: Width of the area to fill, in mm.
        length: Its length, in mm.
        spacing: Centre-to-centre distance between holes.
        stagger: Offset alternate rows by half a cell, for a honeycomb.
        row_step: Distance between rows. ``None`` uses the pitch itself, or
            ``sin(60°)`` of it when staggered — right for a hexagon, whose
            neighbours are the same distance away in all six directions. A
            shape that is not as tall as it is wide states its own: a leaf's
            rows interleave, so its step is well under its width.

    Yields:
        ``(x, y)`` centres, in the area's own frame. Many lie outside it: that
        is what puts a partial hole against each edge.

    """
    if row_step is None:
        row_step = spacing * (0.866 if stagger else 1.0)  # sin(60°) for hex rows
    if spacing <= 0 or row_step <= 0:
        return

    # Anchor a hole on the area's centre and grow outwards, rather than
    # starting at one edge and running to the other. Growing from an edge
    # leaves the lattice wherever the arithmetic puts it: measured on a 96 x 70
    # lid, the right edge lost 56mm³ of material to the border strip and the
    # left only 33mm³, because one side was being cut through the hexes and the
    # other through the webs between them. Anchored at the centre the two sides
    # are mirror images, which is what makes the border look deliberate.
    #
    # One extra ring beyond each edge covers the half-pitch a staggered row is
    # shifted by; the overhang is clipped away with the rest.
    half_columns = math.ceil(width / (2 * spacing)) + 1
    half_rows = math.ceil(length / (2 * row_step)) + 1

    for row in range(-half_rows, half_rows + 1):
        y = length / 2.0 + row * row_step
        offset = spacing / 2.0 if stagger and row % 2 else 0.0
        for column in range(-half_columns, half_columns + 1):
            yield width / 2.0 + column * spacing + offset, y


def _punch(
    shape_at: Callable[[float, float], Bosl2Solid],
    width: float,
    length: float,
    spacing: float,
    hole: float,
    stagger: bool = False,
    row_step: float | None = None,
) -> Bosl2Solid | None:
    """Union one hole per cell.

    Measures the shape rather than assuming its extent: each fill draws a
    different polygon, at a different spin, and what decides whether a hole
    stays inside the border is how far it actually reaches.

    Args:
        shape_at: Called with ``(x, y)``; returns one hole solid in place.
        width: Width of the area to fill, in mm.
        length: Its length, in mm.
        spacing: Centre-to-centre distance between holes.
        hole: The hole's nominal size; ``0`` means none will fit.
        stagger: Offset alternate rows.
        row_step: Distance between rows; ``None`` derives it from the pitch.

    Returns:
        The union of every hole, or ``None`` when none fit.

    """
    if hole <= 0:
        return None

    holes = None
    for x, y in _grid_cells(width, length, spacing, stagger, row_step):
        cut = shape_at(x, y)
        holes = cut if holes is None else holes | cut
    return holes


def _punch_multi(
    shape_at: Callable[
        [float, float],
        Bosl2Solid | PatternResult | tuple[Bosl2Solid, int | Color | None] | None,
    ],
    width: float,
    length: float,
    spacing: float,
    hole: float,
    stagger: bool = False,
    row_step: float | None = None,
) -> PatternResult | None:
    """Union pattern cells into grouped inlays and optional through-holes."""
    if hole <= 0:
        return None

    inlays_by_key: dict[Any, Bosl2Solid] = {}
    through_holes: Bosl2Solid | None = None

    for x, y in _grid_cells(width, length, spacing, stagger, row_step):
        elem = shape_at(x, y)
        if elem is None:
            continue
        if isinstance(elem, PatternResult):
            if elem.holes is not None:
                through_holes = elem.holes if through_holes is None else through_holes | elem.holes
            for s, key in elem.inlays:
                inlays_by_key[key] = s if key not in inlays_by_key else inlays_by_key[key] | s
        elif isinstance(elem, tuple):
            s, key = elem
            inlays_by_key[key] = s if key not in inlays_by_key else inlays_by_key[key] | s
        else:
            inlays_by_key[0] = elem if 0 not in inlays_by_key else inlays_by_key[0] | elem

    if not inlays_by_key and through_holes is None:
        return None

    inlays = [(solid, key) for key, solid in inlays_by_key.items()]
    return PatternResult(inlays=inlays, holes=through_holes)


def _prism(sides: int, across_flats: float, thickness: float, spin: float = 0.0) -> Bosl2Solid:
    """One regular-polygon hole, tall enough to break through the lid."""
    from pybosl2 import regular_prism

    # `inner_radius` is the apothem, which is what sizes a hole: the web left
    # between neighbours is set by how wide the hole is across its flats, not
    # by how far its corners reach.
    return regular_prism(
        sides=sides,
        inner_radius=across_flats / 2.0,
        height=thickness * DEPTH_OVERSHOOT,
        spin=spin,
        **precision_kwargs(),
    )


# ── Fills ─────────────────────────────────────────────────────────────


def _square_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
) -> Bosl2Solid | None:
    """Square holes on a square grid."""
    from pybosl2 import cuboid

    size = hole_size(spacing, web)
    return _punch(
        lambda x, y: cuboid([size, size, thickness * DEPTH_OVERSHOOT]).translate([x, y, thickness / 2]),
        width,
        length,
        spacing,
        size,
    )


def _circle_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
) -> Bosl2Solid | None:
    """Round holes on a square grid."""
    from pybosl2 import cylinder

    size = hole_size(spacing, web)
    return _punch(
        lambda x, y: cylinder(
            height=thickness * DEPTH_OVERSHOOT,
            radius=size / 2,
            **precision_kwargs(),
        ).translate([x, y, thickness / 2]),
        width,
        length,
        spacing,
        size,
    )


_DICE_PIP_OFFSETS: dict[int, list[tuple[float, float]]] = {
    1: [(0.0, 0.0)],
    2: [(-1.0, -1.0), (1.0, 1.0)],
    3: [(-1.0, -1.0), (0.0, 0.0), (1.0, 1.0)],
    4: [(-1.0, -1.0), (-1.0, 1.0), (1.0, -1.0), (1.0, 1.0)],
    5: [(-1.0, -1.0), (-1.0, 1.0), (0.0, 0.0), (1.0, -1.0), (1.0, 1.0)],
    6: [(-1.0, -1.0), (-1.0, 0.0), (-1.0, 1.0), (1.0, -1.0), (1.0, 0.0), (1.0, 1.0)],
}


def _make_die_face(
    val: int,
    size: float,
    height: float,
) -> Bosl2Solid:
    """Build one die face (1-6) of `size` x `size`, with pips cut out."""
    from pybosl2 import cuboid, cylinder

    from pyboxbuilder.rounding import vertical_edges

    rounding = min(size * 0.12, 2.0)
    body = cuboid(
        [size, size, height],
        rounding=rounding,
        edges=vertical_edges(),
    )

    d = size * 0.26
    pip_r = max(0.6, size * 0.08)
    pips: Bosl2Solid | None = None
    for ox, oy in _DICE_PIP_OFFSETS[val]:
        pip = cylinder(
            height=height * 1.1,
            radius=pip_r,
            **precision_kwargs(),
        ).translate([ox * d, oy * d, 0])
        pips = pip if pips is None else pips | pip

    if pips is not None:
        return body - pips
    return body


def _dice_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    hole_ratio: float = 0.5,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Gaming dice faces (D6) with pips on a square grid."""
    size = hole_size(spacing, web)
    if size <= 0:
        return None

    height = thickness * DEPTH_OVERSHOOT
    actual_lid_t = lid_thickness if lid_thickness is not None else thickness
    cut_h = actual_lid_t + 2.0
    cut_z = thickness - actual_lid_t / 2.0

    from pybosl2 import cuboid, cylinder

    from pyboxbuilder.rounding import vertical_edges

    rounding = min(size * 0.12, 2.0)
    body_top = cuboid(
        [size, size, height],
        rounding=rounding,
        edges=vertical_edges(),
    ).translate([0, 0, thickness / 2])
    body_through = cuboid(
        [size, size, actual_lid_t * DEPTH_OVERSHOOT],
        rounding=rounding,
        edges=vertical_edges(),
    ).translate([0, 0, cut_z])

    d = size * 0.26
    pip_r = max(0.6, size * 0.08)

    face_pips_top: dict[int, Bosl2Solid] = {}
    face_pips_through: dict[int, Bosl2Solid] = {}
    face_bodies_cut_top: dict[int, Bosl2Solid] = {}
    face_bodies_cut_through: dict[int, Bosl2Solid] = {}

    for val in range(1, 7):
        pips_top: Bosl2Solid | None = None
        pips_through: Bosl2Solid | None = None
        for ox, oy in _DICE_PIP_OFFSETS[val]:
            p = cylinder(
                height=height * 1.1,
                radius=pip_r,
                **precision_kwargs(),
            ).translate([ox * d, oy * d, thickness / 2])
            p_through = cylinder(
                height=cut_h,
                radius=pip_r,
                **precision_kwargs(),
            ).translate([ox * d, oy * d, cut_z])
            pips_top = p if pips_top is None else pips_top | p
            pips_through = p_through if pips_through is None else pips_through | p_through
        assert pips_top is not None and pips_through is not None
        face_pips_top[val] = pips_top
        face_pips_through[val] = pips_through
        face_bodies_cut_top[val] = body_top - pips_top
        face_bodies_cut_through[val] = body_through - pips_through

    if not inlay:

        def _shape_simple(x: float, y: float) -> Bosl2Solid:
            col = round((x - width / 2.0) / spacing)
            row = round((y - length / 2.0) / spacing)
            val = ((row * 3 + col) % 6) + 1
            return face_bodies_cut_through[val].translate([x, y, 0])

        return _punch(_shape_simple, width, length, spacing, size)

    has_pip_color = bool(colors and len(colors) >= 2)

    def _shape_at(x: float, y: float) -> PatternResult:
        col = round((x - width / 2.0) / spacing)
        row = round((y - length / 2.0) / spacing)
        val = ((row * 3 + col) % 6) + 1

        body_color_idx = 0
        if colors and len(colors) > 2 and not through_holes:
            body_color_idx = (row * 3 + col) % (len(colors) - 1)
            pip_color_idx = len(colors) - 1
        else:
            pip_color_idx = 1

        body_is_through = _is_through_inlay(body_color_idx, through_inlay)
        body_geom = face_bodies_cut_through[val] if body_is_through else face_bodies_cut_top[val]
        body_solid = body_geom.translate([x, y, 0])

        if through_holes:
            pip_hole = face_pips_through[val].translate([x, y, 0])
            return PatternResult(inlays=[(body_solid, body_color_idx)], holes=pip_hole)

        if has_pip_color:
            pip_is_through = _is_through_inlay(pip_color_idx, through_inlay)
            pip_geom = face_pips_through[val] if pip_is_through else face_pips_top[val]
            pip_solid = pip_geom.translate([x, y, 0])
            return PatternResult(inlays=[(body_solid, body_color_idx), (pip_solid, pip_color_idx)])

        return PatternResult(inlays=[(body_solid, body_color_idx)])

    return _punch_multi(_shape_at, width, length, spacing, size)


def _ring_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    hole_ratio: float = 0.5,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Circular rings / washers with an inner hole."""
    from pybosl2 import cylinder

    size = hole_size(spacing, web)
    if size <= 0:
        return None

    r_outer = size / 2.0
    ratio = max(0.1, min(0.9, hole_ratio))
    r_inner = max(0.4, r_outer * ratio)

    height = thickness * DEPTH_OVERSHOOT
    actual_lid_t = lid_thickness if lid_thickness is not None else thickness
    cut_h = actual_lid_t + 2.0
    cut_z = thickness - actual_lid_t / 2.0

    outer_top = cylinder(height=height, radius=r_outer, **precision_kwargs())
    inner_top = cylinder(height=height * 1.1, radius=r_inner, **precision_kwargs())
    ring_top = (outer_top - inner_top).translate([0, 0, thickness / 2])
    inner_disc_top = inner_top.translate([0, 0, thickness / 2])

    outer_through = cylinder(
        height=actual_lid_t * DEPTH_OVERSHOOT, radius=r_outer, **precision_kwargs()
    )
    inner_through = cylinder(
        height=actual_lid_t * DEPTH_OVERSHOOT * 1.1, radius=r_inner, **precision_kwargs()
    )
    ring_through = (outer_through - inner_through).translate([0, 0, cut_z])
    inner_disc_through = cylinder(
        height=actual_lid_t * DEPTH_OVERSHOOT, radius=r_inner, **precision_kwargs()
    ).translate([0, 0, cut_z])

    inner_cut = cylinder(height=cut_h, radius=r_inner, **precision_kwargs()).translate(
        [0, 0, cut_z]
    )

    has_multi_color = bool(colors and len(colors) >= 2)

    if not inlay:
        return _punch(
            lambda x, y: ring_through.translate([x, y, 0]),
            width,
            length,
            spacing,
            size,
        )

    def _shape_ring(x: float, y: float) -> PatternResult | Bosl2Solid:
        col = round((x - width / 2.0) / spacing)
        row = round((y - length / 2.0) / spacing)
        c_idx = (row + col) % len(colors) if colors and len(colors) > 1 else 0

        ring_geom = ring_through if _is_through_inlay(c_idx, through_inlay) else ring_top
        outer_solid = ring_geom.translate([x, y, 0])

        if through_holes:
            hole_solid = inner_cut.translate([x, y, 0])
            return PatternResult(inlays=[(outer_solid, c_idx)], holes=hole_solid)

        if has_multi_color:
            inner_geom = inner_disc_through if _is_through_inlay(1, through_inlay) else inner_disc_top
            inner_solid = inner_geom.translate([x, y, 0])
            return PatternResult(inlays=[(outer_solid, 0), (inner_solid, 1)])

        return outer_solid

    return _punch_multi(_shape_ring, width, length, spacing, size)


def _checker_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    hole_ratio: float = 0.5,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Alternating checkerboard tiles on a square grid."""
    from pybosl2 import cuboid

    size = hole_size(spacing, web)
    if size <= 0:
        return None

    height = thickness * DEPTH_OVERSHOOT
    actual_lid_t = lid_thickness if lid_thickness is not None else thickness
    cut_h = actual_lid_t + 2.0
    cut_z = thickness - actual_lid_t / 2.0

    tile_top = cuboid([size, size, height]).translate([0, 0, thickness / 2])
    tile_through = cuboid([size, size, actual_lid_t * DEPTH_OVERSHOOT]).translate([0, 0, cut_z])
    tile_cut = cuboid([size, size, cut_h]).translate([0, 0, cut_z])

    if not inlay:

        def _shape_cut(x: float, y: float) -> Bosl2Solid | None:
            col = round((x - width / 2.0) / spacing)
            row = round((y - length / 2.0) / spacing)
            if (row + col) % 2 == 0:
                return tile_through.translate([x, y, 0])
            return None

        holes = None
        for x, y in _grid_cells(width, length, spacing):
            cut = _shape_cut(x, y)
            if cut is not None:
                holes = cut if holes is None else holes | cut
        return holes

    def _shape_checker(x: float, y: float) -> PatternResult | tuple[Bosl2Solid, int]:
        col = round((x - width / 2.0) / spacing)
        row = round((y - length / 2.0) / spacing)
        tile_type = (row + col) % 2

        tile_geom = tile_through if _is_through_inlay(tile_type, through_inlay) else tile_top

        if through_holes:
            if tile_type == 0:
                return (tile_geom.translate([x, y, 0]), 0)
            return PatternResult(holes=tile_cut.translate([x, y, 0]))

        return (tile_geom.translate([x, y, 0]), tile_type)

    return _punch_multi(_shape_checker, width, length, spacing, size)


POINTY_TOP_SPIN = 30.0
"""Rotation that stands a hexagon on a flat, with its flats left and right.

`regular_prism` draws a hexagon with a vertex to the right — flats top and
bottom — and the staggered lattice below needs the opposite: flats *left and
right*, so a row's neighbours sit across-flats from each other and the next row
nests into the notches between them. Without this the lattice was tiling one
orientation with the spacing of the other, which left the rows barely clearing
each other horizontally and floating apart vertically. It is not a honeycomb
until the hexagon and the lattice agree.
"""


def _hex_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    dense: bool = False,
) -> Bosl2Solid | None:
    """Hexagonal holes in staggered rows — a true honeycomb.

    Every neighbour, in the row and in the rows either side, sits exactly one
    pitch away: the horizontal pitch is the hole's width plus the web, and the
    rows step ``sin(60°)`` of that while offsetting half a pitch. So the web is
    the same in all six directions, which is what makes it a honeycomb rather
    than rows of hexagons.
    """
    step = spacing * (DENSE_SPACING_SHARE if dense else 1.0)
    size = hole_size(step, web)
    return _punch(
        lambda x, y: _prism(6, size, thickness, POINTY_TOP_SPIN).translate([x, y, thickness / 2]),
        width,
        length,
        step,
        size,
        stagger=True,
    )


def _triangle_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    dense: bool = False,
) -> Bosl2Solid | None:
    """Triangular holes on an isometric grid, alternating point-up and point-down."""
    from pybosl2 import regular_prism

    step = spacing * (DENSE_SPACING_SHARE if dense else 1.0)
    gap = DEFAULT_WEB_MM if web is None else max(web, MIN_WEB_MM)
    s_hole = step - ROOT_THREE * gap
    if s_hole < MIN_HOLE_MM:
        return None
    r_hole = s_hole / (2.0 * ROOT_THREE)

    row_step = step * ROOT_THREE / 2.0  # Height of equilateral triangle row band
    height = thickness * DEPTH_OVERSHOOT

    hole_up = regular_prism(3, inner_radius=r_hole, height=height, spin=90.0, **precision_kwargs())
    hole_down = regular_prism(3, inner_radius=r_hole, height=height, spin=270.0, **precision_kwargs())

    half_cols = math.ceil(width / (2.0 * step)) + 1
    half_rows = math.ceil(length / (2.0 * row_step)) + 1

    holes = None
    for j in range(-half_rows, half_rows + 1):
        y_band = length / 2.0 + j * row_step
        x_offset = (j % 2) * (step / 2.0)
        for k in range(-half_cols, half_cols + 1):
            x_base = width / 2.0 + k * step + x_offset
            cut_up = hole_up.translate([x_base, y_band - row_step / 6.0, thickness / 2.0])
            cut_down = hole_down.translate([x_base + step / 2.0, y_band + row_step / 6.0, thickness / 2.0])
            holes = cut_up if holes is None else holes | cut_up
            holes = holes | cut_down
    return holes


def _octagon_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
) -> Bosl2Solid | None:
    """Octagonal holes on a square grid, leaving small square webs."""
    size = hole_size(spacing, web)
    return _punch(
        lambda x, y: _prism(8, size, thickness, 22.5).translate([x, y, thickness / 2]),
        width,
        length,
        spacing,
        size,
    )


VORONOI_SEED = 42
"""Fixed seed, so a lid's pattern is the same on every build.

The pattern is part of the exported geometry and is what the export fingerprint
is taken over, so a fresh random layout each run would rewrite the file forever.
"""

VORONOI_JITTER = 0.99
"""How much of its cell a seed point may roam, as a share.

Near 1, so the points are all but uniformly scattered and the cells come out
genuinely irregular. Lower it and the cells converge on a square grid — which is
the pattern this one exists *not* to be.
"""

VORONOI_CORNER_MM = 1.0
"""Radius the cell corners are rounded by.

A Voronoi cell is a polygon, and its corners are where three cells meet at a
point. Left sharp, that point is a stress raiser in a lid whose whole job is to
be thin. The rounding is done by cutting the cells back further and growing them
returned after, so the web keeps its width along the edges and only opens out at
the junctions.
"""

VORONOI_NEIGHBOUR_REACH = 2.1 * 1.4142135623730951
"""How far a cell looks for the neighbours that bound it, in cell sizes.

A Voronoi cell is bounded by its Delaunay neighbours, which on a jittered grid
are near — but "near" has to be generous enough to cover a point that wandered
into one corner of its cell and a neighbour that wandered to the far side of
its own. Anything beyond this cannot cut the cell, so testing it is only cost.
"""


def _voronoi_points(width: float, length: float, spacing: float) -> list[tuple[float, float]]:
    """Seed points: one per cell of a grid, each scattered within its cell.

    Args:
        width: Width of the area to fill, in mm.
        length: Its length, in mm.
        spacing: The grid's cell size.

    Returns:
        The points, including the ones outside the area. A cell only comes out
        the right shape if it has neighbours on every side, so the ring beyond
        the edge is what makes the cells *at* the edge real rather than bounded
        by nothing.

    """
    rng = random.Random(VORONOI_SEED)
    roam = spacing * VORONOI_JITTER / 2.0
    return [
        (x + rng.uniform(-roam, roam), y + rng.uniform(-roam, roam)) for x, y in _grid_cells(width, length, spacing)
    ]


def _voronoi_cell(
    point: tuple[float, float],
    points: list[tuple[float, float]],
    inset: float,
    reach: float,
) -> Bosl2Shape2D | None:
    """Return the cell around `point`, pulled in by `inset` on every side.

    A point's cell is everywhere closer to it than to any other point, which is
    the intersection of one half-plane per neighbour: the side of their
    perpendicular bisector that `point` is on. Insetting each half-plane rather
    than the finished polygon is what makes the web an even width — every edge
    moves in by the same amount, whatever angle it sits at.

    Args:
        point: The cell's seed.
        points: Every seed, this one included.
        inset: How far to pull each bounding edge back towards `point`.
        reach: Ignore neighbours further off than this; they cannot bound it.

    Returns:
        The cell, or ``None`` when no neighbour was close enough to bound it.

    """
    import pybosl2 as s2
    from pybosl2 import Path2D

    px, py = point
    poly: list[tuple[float, float]] = [
        (px - reach, py - reach),
        (px + reach, py - reach),
        (px + reach, py + reach),
        (px - reach, py + reach),
    ]
    bounded = False
    for other in points:
        dx, dy = other[0] - px, other[1] - py
        distance = math.hypot(dx, dy)
        if distance <= 1e-9 or distance > reach:
            continue
        bounded = True
        # Outward unit normal toward `other`; kept half-plane is nx*x + ny*y <= c.
        nx, ny = dx / distance, dy / distance
        mx = (px + other[0]) / 2.0 - nx * inset
        my = (py + other[1]) / 2.0 - ny * inset
        c = nx * mx + ny * my

        clipped: list[tuple[float, float]] = []
        n = len(poly)
        for i in range(n):
            a = poly[i]
            b = poly[(i + 1) % n]
            da = nx * a[0] + ny * a[1] - c
            db = nx * b[0] + ny * b[1] - c
            if da <= 0.0:
                clipped.append(a)
                if db > 0.0:
                    t = da / (da - db)
                    clipped.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            elif db <= 0.0:
                t = da / (da - db)
                clipped.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        poly = clipped
        if len(poly) < 3:
            return None

    if not bounded or len(poly) < 3:
        return None

    # Drop near-duplicate consecutive vertices so libfive/OpenSCAD never sees zero-length edges.
    clean: list[tuple[float, float]] = []
    for pt in poly:
        if not clean or math.hypot(pt[0] - clean[-1][0], pt[1] - clean[-1][1]) > 1e-6:
            clean.append(pt)
    if len(clean) >= 2 and math.hypot(clean[0][0] - clean[-1][0], clean[0][1] - clean[-1][1]) <= 1e-6:
        clean.pop()
    if len(clean) < 3:
        return None

    return s2.polygon(Path2D([[x, y] for x, y in clean]))


def _voronoi_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
) -> Bosl2Solid | None:
    """Irregular cells with an even web between them — a true Voronoi.

    Each cell is the region closer to its own seed than to any other, so the
    cells **tile**: the material left over is exactly the web, and the lid comes
    out as a net rather than as a sheet with holes punched in it.

    This was round holes on a jittered grid, which is a scatter of circles and
    reads as one. What makes a Voronoi look like a Voronoi is that neighbouring
    cells share a straight edge, and circles never do (FR-023).
    """
    if hole_size(spacing, web) <= 0:
        return None
    gap = DEFAULT_WEB_MM if web is None else max(web, MIN_WEB_MM)
    corner = min(VORONOI_CORNER_MM, gap)

    points = _voronoi_points(width, length, spacing)
    reach = spacing * VORONOI_NEIGHBOUR_REACH
    # Cut back by the corner radius as well, then grow it all back at the end:
    # that rounds the junctions without widening the web along the edges.
    inset = gap / 2.0 + corner

    cells = None
    for point in points:
        cell = _voronoi_cell(point, points, inset, reach)
        if cell is not None:
            cells = cell if cells is None else cells | cell
    if cells is None:
        return None

    height = thickness * DEPTH_OVERSHOOT
    return cells.offset(radius=corner).linear_extrude(height=height).translate([0.0, 0.0, -(height - thickness) / 2.0])


LEAF_ASPECT = 2.0
"""How many times longer a leaf is than it is wide.

Two-to-one is the ratio at which a pointed oval stops reading as an eye and
starts reading as a leaf. It also sets how far the rows interleave, so it is one
number rather than two: see ``_leaf_row_step``.
"""

LEAF_MIDRIB_MIN_HALF_MM = 1.5
"""Narrowest half-leaf worth cutting either side of a midrib.

Below this the rib has split one hole into two slits, which reads as a crack in
the lid rather than as a leaf, so the leaf is cut whole instead.
"""


def _leaf_half_height(x: float, half_length: float, half_width: float) -> float:
    """Half the leaf's height at `x` from its centre — its outline, as a curve.

    The leaf is the lens where two equal circles overlap, so each side of it is
    a circular arc. A circle of radius R whose arc spans ``half_length`` and
    rises ``half_width`` is the same chord problem the fingernail dish solves:
    ``R = (a² + b²) / 2b``.

    Args:
        x: Distance from the leaf's centre along its long axis.
        half_length: Half the leaf's length — its tip, where the height is 0.
        half_width: Half its width at the middle, where the height is greatest.

    Returns:
        Half the leaf's height there, or ``0`` beyond its tips.

    """
    if abs(x) >= half_length:
        return 0.0
    ball = (half_length**2 + half_width**2) / (2 * half_width)
    return math.sqrt(ball**2 - x**2) - (ball - half_width)


def _leaf_row_step(half_length: float, half_width: float, web: float) -> float:
    """How far apart leaf rows sit, given that they interleave.

    Offset rows do not need a full leaf-width between them. A row is shifted
    half a pitch, so where one leaf is at its widest its neighbours above and
    below are near their tips, and the rows nest into each other. Stepping by
    the full width instead would leave a band of solid lid along every row —
    the leaves would read as stripes rather than as foliage.

    How far they nest is a property of the outline, so it is measured rather
    than guessed: the closest the two rows come is at the midpoint between the
    offset centres, where by symmetry both leaves are the same height.

    Args:
        half_length: Half a leaf's length.
        half_width: Half its width.
        web: Material to leave between the rows.

    Returns:
        The row-to-row distance that leaves exactly `web` between them.

    """
    # Half the pitch along the row, so the midpoint between a leaf and its
    # neighbour in the row below is a quarter of the pitch from each.
    quarter_pitch = (2 * half_length + web) / 4.0
    return web + 2 * _leaf_half_height(quarter_pitch, half_length, half_width)


def _leaf(length: float, width: float, thickness: float, rib: float) -> Bosl2Solid:
    """One leaf-shaped hole, lying along X, tall enough to break through."""
    from pybosl2 import cuboid, cylinder

    half_length, half_width = length / 2.0, width / 2.0
    ball = (half_length**2 + half_width**2) / (2 * half_width)
    height = thickness * DEPTH_OVERSHOOT
    # The lens two overlapping circles leave. Each is offset until its near
    # edge reaches the leaf's midline plus half its width.
    disc = cylinder(height=height, radius=ball, **precision_kwargs())
    leaf = disc.translate([0, half_width - ball, 0]) & disc.translate([0, ball - half_width, 0])
    if rib <= 0 or width / 2.0 - rib / 2.0 < LEAF_MIDRIB_MIN_HALF_MM:
        return leaf
    # The midrib: a bar of lid left along the leaf's spine. It is what tells a
    # viewer this is a leaf rather than a pointed oval, and it braces the
    # widest part of the hole, which is where a perforated lid gives way.
    return leaf - cuboid([length, rib, height * 2])


def _leaf_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
) -> Bosl2Solid | None:
    """Pointed-oval leaves with midribs, interlocking in offset rows.

    The pitch names the leaf's **length**, as it names a hexagon's width: what
    a caller sets is how far apart the holes are, and the shape fills that. A
    leaf is half as wide as it is long, and the rows nest into one another by
    the amount its taper allows, so the web is even across the lid rather than
    only along the rows.
    """
    leaf_length = hole_size(spacing, web)
    if leaf_length <= 0:
        return None
    leaf_width = leaf_length / LEAF_ASPECT
    gap = DEFAULT_WEB_MM if web is None else max(web, MIN_WEB_MM)
    rib = max(MIN_WEB_MM, gap / 2.0)

    return _punch(
        lambda x, y: _leaf(leaf_length, leaf_width, thickness, rib).translate([x, y, thickness / 2]),
        width,
        length,
        spacing,
        leaf_length,
        stagger=True,
        row_step=_leaf_row_step(leaf_length / 2.0, leaf_width / 2.0, gap),
    )


LEAF_VEIN_BRANCHES = ((-0.45, 0.05), (0.05, 0.45), (0.45, 0.80))
"""Where each side vein leaves the midrib and where it lands, as fractions.

The first number is how far along the leaf's half-width the vein leaves the
midrib; the second is how far along the tip-side margin it lands. Both ends sit
**on** other material — the midrib and the outline — because a vein floating
loose in a hole is an island the printer has nothing to build on.

None of them starts at the leaf's base. Three leaves meet at each base, so veins
converging there compound into a six-pointed star across the lattice and the
leaf stops being legible: what the eye picks out is the star, not the outline
around it. Starting them along the midrib instead costs nothing and keeps each
leaf reading as one.
"""

LEAF_VEIN_SHARE = 0.5
"""How thick a vein is next to the web between leaves."""


def tessellating_leaf_path(section: float) -> list[tuple[float, float]]:
    """Return the outline of a leaf that tiles the plane, tip towards +X.

    Seven points, of which the useful fact is how their edges pair up. The two
    long edges to the tip are equal and opposite to the two from the base, so
    each is another leaf's edge under translation; the base's single long edge
    is matched by the *two* short notch edges of two different neighbours. That
    is what makes this leaf a tile rather than a leaf-shaped blob: it meets its
    neighbours edge to edge, with nothing left over between them.

    Args:
        section: The leaf's quarter-height — the module this is built from. The
            leaf comes out ``4 × section`` from notch to notch and
            ``2√3 × section`` from base to tip.

    Returns:
        The outline, anticlockwise, centred on the midrib's midpoint.

    """
    half_width = section * ROOT_THREE
    return [
        (half_width, 0.0),
        (0.0, section),
        (0.0, 2 * section),
        (-half_width, section),
        (-half_width, -section),
        (0.0, -2 * section),
        (0.0, -section),
    ]


def _leaf_veins(section: float, thickness: float) -> Bosl2Shape2D:
    """Return a midrib and its branches, as material to leave inside a leaf.

    A midrib from base to tip, and three pairs of side veins running forward
    from it to the tip-side margin. Every one ends on the outline or on the
    midrib, so nothing in here is an island for the printer to start in mid-air,
    and the midrib braces the middle of the hole, which is where a perforated
    lid gives way.

    That is the whole of it. The pattern this is modelled on branches each vein
    twice more and rotates the sub-branches about the base; drawn at a lid's
    scale the detail closes up into a blur, and the strokes that produced it
    were positioned by constants that only held at one leaf size.

    Args:
        section: The leaf's quarter-height, as :func:`tessellating_leaf_path`.
        thickness: How wide to draw each vein.

    Returns:
        The veins, in the leaf's own frame.

    """
    import pybosl2 as s2

    half_width = section * ROOT_THREE

    def stroke(start: tuple[float, float], end: tuple[float, float]) -> Bosl2Shape2D:
        length = math.dist(start, end)
        angle = math.degrees(math.atan2(end[1] - start[1], end[0] - start[0]))
        return s2.rect([length, thickness]).rotate(angle).translate([(start[0] + end[0]) / 2, (start[1] + end[1]) / 2])

    veins = stroke((-half_width, 0.0), (half_width, 0.0))
    for sign in (1, -1):
        for from_rib, to_margin in LEAF_VEIN_BRANCHES:
            # The tip-side margin runs from the notch corner (0, section) to the
            # tip (half_width, 0), so one fraction gives both of a point on it.
            veins = veins | stroke(
                (from_rib * half_width, 0.0),
                (to_margin * half_width, sign * section * (1.0 - to_margin)),
            )
    return veins


def _leaf_tessellation_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    veins: bool = False,
) -> Bosl2Solid | None:
    """Leaves that tile the lid edge to edge, leaving their outlines and veins.

    Unlike :func:`_leaf_fill`, which spaces pointed ovals out and solves for the
    gap between them, these leaves **tessellate**: the tile covers the plane, so
    the material left is exactly the web, and it comes out as a net of leaf
    outlines rather than as a field with holes in it.

    The pitch is what it is everywhere else — the distance from one hole to the
    next — which for this tile is the leaf's own base-to-tip length, since a
    leaf's tip lands on its neighbour's base.
    """
    if hole_size(spacing, web) <= 0:
        return None
    gap = DEFAULT_WEB_MM if web is None else max(web, MIN_WEB_MM)

    import pybosl2 as s2
    from pybosl2 import Path2D

    # `spacing` is the lattice pitch along a row, which for this tile is twice
    # the leaf's half-width, so the leaf is built from the section that gives it.
    section = spacing / (2 * ROOT_THREE)
    outline = s2.polygon(Path2D([[x, y] for x, y in tessellating_leaf_path(section)])).offset(delta=-gap / 2.0)
    if veins:
        outline = outline - _leaf_veins(section, max(MIN_WEB_MM, gap * LEAF_VEIN_SHARE))

    height = thickness * DEPTH_OVERSHOOT
    hole = outline.linear_extrude(height=height).translate([0, 0, -(height - thickness) / 2.0])

    # Rows step half the leaf's height and shift half a pitch, which is the
    # lattice the tile actually tessellates on: each leaf's notches take the
    # neighbouring row's tips.
    return _punch(
        lambda x, y: hole.translate([x, y, 0]),
        width,
        length,
        spacing,
        spacing,
        stagger=True,
        row_step=2 * section,
    )


_DEFAULT_TESSELLATION_PALETTES: dict[str, tuple[Color, ...]] = {
    "stepped_cube": (
        Color("#f7f749"),
        Color("#6366cf"),
        Color("#23c48e"),
        Color("#5c5d99"),
    ),
    "tumbling_blocks": (
        Color("#f5e663"),
        Color("#4ecdc4"),
        Color("#3b5284"),
    ),
    "chevron": (
        Color("#f4a261"),
        Color("#2a9d8f"),
    ),
    "penrose": (
        Color("#f4d35e"),
        Color("#ee964b"),
        Color("#2a9d8f"),
        Color("#264653"),
    ),
    "ammann_beenker": (
        Color("#f4d35e"),
        Color("#4ecdc4"),
        Color("#e76f51"),
        Color("#1d3557"),
    ),
}


def _inset_rhombus(
    pts: list[tuple[float, float]],
    inset_dist: float,
) -> list[tuple[float, float]] | None:
    """Inset a 4-vertex rhombus by perpendicular distance ``inset_dist`` on all edges."""
    if inset_dist <= 0.0:
        return pts
    cx = sum(p[0] for p in pts) / 4.0
    cy = sum(p[1] for p in pts) / 4.0
    e1x, e1y = pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]
    e2x, e2y = pts[3][0] - pts[0][0], pts[3][1] - pts[0][1]
    cross = abs(e1x * e2y - e1y * e2x)
    edge = math.hypot(e1x, e1y)
    if edge <= 1e-9 or cross <= 1e-9:
        return None
    # Twice the inradius of the rhombus is (cross / edge) = edge * sin(theta).
    two_inradius = cross / edge
    scale = 1.0 - (2.0 * inset_dist) / two_inradius
    if scale <= 0.12:
        return None
    return [(cx + (px - cx) * scale, cy + (py - cy) * scale) for px, py in pts]


def _rhombic_tessellation_fill(
    kind: str,
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Build a through-hole or multi-color inlaid rhombic tessellation."""
    if hole_size(spacing, web) <= 0:
        return None

    import pybosl2 as s2
    from pybosl2 import Path2D

    from pyboxbuilder.lid.tilings import (
        chevron_tiling,
        multigrid_colored_tiling,
        stepped_cube_tiling,
        tumbling_blocks_tiling,
    )

    default_palette = _DEFAULT_TESSELLATION_PALETTES[kind]
    use_custom_palette = bool(colors and len(colors) >= 2)
    target_colors = (
        len(colors)
        if (colors is not None and len(colors) >= 2)
        else (2 if (colors and len(colors) == 1 and through_holes) else len(default_palette))
    )

    gap = DEFAULT_WEB_MM if web is None else max(web, MIN_WEB_MM)
    # Derive rhombus side length so the narrowest tile holds both the web and MIN_HOLE_MM
    if kind == "penrose":
        min_sin = math.sin(math.pi / 5.0)
        edge = max(spacing * 0.75, (gap + MIN_HOLE_MM) / min_sin)
        raw_tiles = multigrid_colored_tiling(width, length, 5, edge, num_colors=target_colors)
    elif kind == "ammann_beenker":
        min_sin = math.sin(math.pi / 4.0)
        edge = max(spacing * 0.75, (gap + MIN_HOLE_MM) / min_sin)
        raw_tiles = multigrid_colored_tiling(width, length, 4, edge, num_colors=target_colors)
    elif kind == "stepped_cube":
        min_sin = ROOT_THREE / 2.0
        edge = max(spacing * 0.70, (gap + MIN_HOLE_MM) / min_sin)
        raw_tiles = stepped_cube_tiling(width, length, edge)
    elif kind == "tumbling_blocks":
        min_sin = ROOT_THREE / 2.0
        edge = max(spacing * 0.70, (gap + MIN_HOLE_MM) / min_sin)
        raw_tiles = tumbling_blocks_tiling(width, length, edge)
    elif kind == "chevron":
        min_sin = ROOT_THREE / 2.0
        edge = max(spacing * 0.70, (gap + MIN_HOLE_MM) / min_sin)
        raw_tiles = chevron_tiling(width, length, edge)
    else:
        raise ValueError(f"Unknown rhombic tessellation kind: {kind!r}")

    inset_d = (gap / 2.0) if not inlay else (min(gap, 0.8) / 2.0 if web is None else max(0.02, web) / 2.0)

    margin_pad = edge * 1.5
    grouped_2d: dict[int, Bosl2Shape2D] = {}
    all_2d: Bosl2Shape2D | None = None

    for pts, raw_idx in raw_tiles:
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        if max(xs) < -margin_pad or min(xs) > width + margin_pad:
            continue
        if max(ys) < -margin_pad or min(ys) > length + margin_pad:
            continue
        inset_pts = _inset_rhombus(pts, inset_d)
        if inset_pts is None:
            continue
        poly_2d = s2.polygon(Path2D([[px, py] for px, py in inset_pts]))
        if not inlay:
            all_2d = poly_2d if all_2d is None else all_2d | poly_2d
        else:
            if kind == "stepped_cube" and use_custom_palette and not through_holes and colors is not None:
                if len(colors) == 2:
                    c_idx = 0 if raw_idx in (0, 1) else 1
                elif len(colors) == 3:
                    c_idx = 0 if raw_idx in (0, 1) else (raw_idx - 1)
                else:
                    c_idx = raw_idx % len(colors)
            else:
                c_idx = raw_idx
            grouped_2d[c_idx] = poly_2d if c_idx not in grouped_2d else (grouped_2d[c_idx] | poly_2d)

    height = thickness * DEPTH_OVERSHOOT
    if not inlay:
        if all_2d is None:
            return None
        return all_2d.linear_extrude(height=height).translate([0.0, 0.0, -(height - thickness) / 2.0])

    if not grouped_2d:
        return None

    actual_lid_t = lid_thickness if lid_thickness is not None else thickness
    through_h = actual_lid_t * DEPTH_OVERSHOOT
    through_z0 = thickness - actual_lid_t - (through_h - actual_lid_t) / 2.0
    top_z0 = -(height - thickness) / 2.0

    sorted_keys = sorted(grouped_2d.keys())
    hole_group_key = sorted_keys[-1] if (through_holes and len(sorted_keys) >= 2) else None

    inlays: list[tuple[Bosl2Solid, int | Color | None]] = []
    holes_solid: Bosl2Solid | None = None

    for c_idx in sorted_keys:
        shape_2d = grouped_2d[c_idx]
        if hole_group_key is not None and c_idx == hole_group_key:
            cut_h = actual_lid_t + 2.0
            holes_solid = shape_2d.linear_extrude(height=cut_h).translate(
                [0.0, 0.0, thickness - actual_lid_t - 1.0]
            )
            continue

        is_thru = _is_through_inlay(c_idx, through_inlay)
        ext_h = through_h if is_thru else height
        ext_z = through_z0 if is_thru else top_z0
        part_3d = shape_2d.linear_extrude(height=ext_h).translate([0.0, 0.0, ext_z])

        if use_custom_palette and colors is not None:
            color_key: int | Color | None = colors[c_idx % len(colors)]
        elif colors and len(colors) == 1 and through_holes:
            color_key = colors[0]
        else:
            color_key = default_palette[c_idx % len(default_palette)]
        inlays.append((part_3d, color_key))

    return PatternResult(inlays=inlays, holes=holes_solid)


def _stepped_cube_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Stepped 3D cube and diamond rhombic tessellation fill."""
    return _rhombic_tessellation_fill(
        "stepped_cube",
        width,
        length,
        thickness,
        spacing,
        web,
        colors=colors,
        through_holes=through_holes,
        inlay=inlay,
        lid_thickness=lid_thickness,
        through_inlay=through_inlay,
    )


def _tumbling_blocks_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Classic 3-rhombus isometric cube (tumbling blocks) tessellation fill."""
    return _rhombic_tessellation_fill(
        "tumbling_blocks",
        width,
        length,
        thickness,
        spacing,
        web,
        colors=colors,
        through_holes=through_holes,
        inlay=inlay,
        lid_thickness=lid_thickness,
        through_inlay=through_inlay,
    )


def _chevron_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Interlocking 60°/120° herringbone chevron rhombus tessellation fill."""
    return _rhombic_tessellation_fill(
        "chevron",
        width,
        length,
        thickness,
        spacing,
        web,
        colors=colors,
        through_holes=through_holes,
        inlay=inlay,
        lid_thickness=lid_thickness,
        through_inlay=through_inlay,
    )


def _penrose_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Ten-fold quasiperiodic Penrose rhombus tessellation fill."""
    return _rhombic_tessellation_fill(
        "penrose",
        width,
        length,
        thickness,
        spacing,
        web,
        colors=colors,
        through_holes=through_holes,
        inlay=inlay,
        lid_thickness=lid_thickness,
        through_inlay=through_inlay,
    )


def _ammann_beenker_fill(
    width: float,
    length: float,
    thickness: float,
    spacing: float,
    web: float | None = None,
    colors: Sequence[Color] | None = None,
    through_holes: bool = False,
    inlay: bool = False,
    lid_thickness: float | None = None,
    through_inlay: bool | Sequence[int] = False,
) -> Bosl2Solid | PatternResult | None:
    """Eight-fold quasiperiodic Ammann–Beenker rhombus tessellation fill."""
    return _rhombic_tessellation_fill(
        "ammann_beenker",
        width,
        length,
        thickness,
        spacing,
        web,
        colors=colors,
        through_holes=through_holes,
        inlay=inlay,
        lid_thickness=lid_thickness,
        through_inlay=through_inlay,
    )


_PATTERN_FILLS: dict[
    PatternType,
    Callable[..., Bosl2Solid | PatternResult | None],
] = {
    PatternType.NONE: lambda w, l, t, s, web: None,
    PatternType.SOLID: lambda w, l, t, s, web: None,
    PatternType.SQUARE: _square_fill,
    PatternType.CIRCLE: _circle_fill,
    PatternType.HEX: _hex_fill,
    PatternType.DENSE_HEX: lambda w, l, t, s, web: _hex_fill(w, l, t, s, web, dense=True),
    PatternType.TRIANGLE: _triangle_fill,
    PatternType.DENSE_TRIANGLE: lambda w, l, t, s, web: _triangle_fill(w, l, t, s, web, dense=True),
    PatternType.OCTAGON: _octagon_fill,
    PatternType.VORONOI: _voronoi_fill,
    PatternType.LEAF: _leaf_fill,
    PatternType.LEAF_TESSELLATION: _leaf_tessellation_fill,
    PatternType.LEAF_VEINS: lambda w, l, t, s, web: _leaf_tessellation_fill(w, l, t, s, web, veins=True),
    PatternType.DICE: _dice_fill,
    PatternType.RING: _ring_fill,
    PatternType.CHECKER: _checker_fill,
    PatternType.STEPPED_CUBE: _stepped_cube_fill,
    PatternType.TUMBLING_BLOCKS: _tumbling_blocks_fill,
    PatternType.CHEVRON: _chevron_fill,
    PatternType.PENROSE: _penrose_fill,
    PatternType.AMMANN_BEENKER: _ammann_beenker_fill,
}
"""Every pattern the library can draw.

A member of :class:`PatternType` missing from here is a bug in one of the two,
which is what :func:`build_pattern` checks rather than papering over.
"""
