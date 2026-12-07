# SPDX-License-Identifier: Apache-2.0
"""BoxBuilder base class and registry stub."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, ClassVar

from pybosl2 import Color

from pyboxbuilder.enums import (
    BoxType,
    CatchType,
    FingerCut,
    InterlockType,
    MagnetType,
    PatternType,
    ScoopSide,
    StackableMode,
    StackableShape,
)

if TYPE_CHECKING:
    from pyboxbuilder.compartments.builder import CompartmentBuilder
    from pyboxbuilder.compartments.element import CompartmentElement
    from pyboxbuilder.lid.builder import LidBuilder, PatternBuilder


CARD_THICKNESS_MM = 0.6
"""One standard board game card. Sleeved cards run nearer 0.8mm."""

CARD_SLACK_MM = 1.0
"""Clearance around a card stack, so it goes in and comes out freely."""

DEFAULT_FINGER_WIDTH_MM = 28.0
"""How wide a finger cut is when nothing says otherwise — a fingertip (FR-051)."""



@dataclass(frozen=True)
class BoxBuilder:
    """Base builder for all box types.

    Carries common fields shared by every box type. Subclassed by
    type-specific builders that add their own typed fields.
    """

    box_type: ClassVar[BoxType]
    label: str
    """Box identifier, used for file naming."""
    box_id: str | None = None
    """Unique instance identifier; defaults to label."""
    size: tuple[float, float, float] | None = None
    """Box dimensions [W, L, H] in mm. None = auto-compute from compartments."""
    position: tuple[float, float, float] | None = None
    """Manual packing position override [X, Y, Z] in mm."""
    pack_rotation: tuple[float, float, float] | None = None
    """Optional 3D packing rotation ``(rx, ry, rz)`` in degrees (multiples of 90°).

    The box is still built and exported flat in its own local frame ``size`` for
    3D printing, and rotated by ``pack_rotation`` when positioned inside the game box."""
    nested_in: str | None = None
    """Optional label of an enclosing parent box that this tray drops inside
    (e.g. an upper token tray seated inside a full-height slipover lid)."""
    stackable: StackableMode | None = None
    """Interlocking rim / stacking mode; ``None`` means not stackable."""
    stackable_shape: StackableShape | None = None
    """3D-printable geometry profile for feet/indents (PYRAMIDS, PYRAMID, CONE, PATTERN, FLAT)."""
    stackable_pyramid_count: int | tuple[int, ...] | None = None
    """Pyramid grid config per corner pad (int N, 2-tuple (nx, ny), or 4-tuple (c_fl, c_fr, c_bl, c_br))."""
    stackable_top_pyramid_count: int | tuple[int, ...] | None = None
    """Pyramid grid config for the top lid/rim; ``None`` falls back to ``stackable_pyramid_count``."""
    stackable_bottom_pyramid_count: int | tuple[int, ...] | None = None
    """Pyramid grid config for the bottom floor sockets; ``None`` falls back to ``stackable_pyramid_count``."""
    stackable_top: bool = True
    """Whether to generate top stacking bosses/ridges on the lid or top rim (False on topmost box)."""
    stackable_bottom: bool = True
    """Whether to cut bottom stacking sockets/grooves into the floor (False on bottommost box)."""
    stackable_printer_safe: bool = True
    """Keep the box bottom flat on the print bed (z = 0) with recessed 45-degree sockets and top bosses."""
    stackable_pattern: PatternType | None = None
    """Pattern type used for pattern-matched stacking; ``None`` derives from lid pattern or defaults to HEX."""
    stackable_pattern_spacing: float | None = None
    """Cell spacing in mm for pattern-matched stacking; ``None`` derives from lid pattern or footprint."""
    stackable_pattern_web: float | None = None
    """Rib web width in mm for pattern-matched stacking; ``None`` derives from lid pattern or DEFAULT_WEB_MM."""
    stackable_pattern_border: float | None = None
    """Border margin in mm for pattern-matched stacking; ``None`` derives from lid pattern or LID_BORDER_MM."""
    stackable_thickness: float | None = None
    """Interlocking rim thickness for stackable boxes."""
    stackable_fit_offset: float = 0.15
    """Clearance offset between stacked feet/rim and matching socket."""
    stackable_foot_size: float | None = None
    """Width/diameter of locator feet in mm; ``None`` derives it from wall_thickness."""
    stackable_foot_height: float = 1.6
    """Height of protruding locator feet / depth of matching indents in mm."""
    stackable_foot_inset: float | None = None
    """Inset distance from perimeter in mm; ``None`` derives it from wall_thickness / 2."""
    magnet_type: MagnetType | None = None
    """Magnet slot shape; ``None`` or :attr:`MagnetType.NONE` means no magnets."""
    magnet_size: tuple[float, float, float] | None = None
    """Magnet slot dimensions [diameter_or_width, length, depth]."""
    final_size: tuple[float, float, float] | None = None
    """Resolved size after packing; set-once frozen during export."""
    expandable: bool = True
    """Box can be auto-sized larger during packing."""
    expandable_width: bool = True
    """Width axis can expand."""
    expandable_length: bool = True
    """Length axis can expand."""
    no_rotate: bool = False
    """Prevent 3D packer from rotating the box (keeps compartment layout directional)."""
    expandable_height: bool = True
    """Whether small vertical gaps (<= ``Project.max_height_absorb``) above this box may be absorbed into its height."""
    wall_thickness: float | None = None
    """Per-box wall thickness override; None uses project default."""
    floor_thickness: float | None = None
    """Per-box floor thickness override."""
    lid_thickness: float | None = None
    """Per-box lid thickness override."""
    rounding: float | None = None
    """Edge radius for this box's exposed edges; None uses the project default."""
    base_rounding: float | None = None
    """Edge radius for this box body's base; None uses wall_thickness."""
    base_chamfer: float | bool | None = None
    """Bottom chamfer in mm, or True for 3.0mm; None defaults to rounded base."""
    inner_rounding: float | None = None
    """Edge radius where a partial lid grips this body; None uses half the outer radius."""
    lid: LidBuilder | None = None
    """Lid decoration configuration."""
    pattern: PatternBuilder | PatternType | str | None = None
    """Lid through-hole or surface pattern shortcut; sets or overrides lid.pattern."""
    pattern_color: Color | str | None = None
    """Colour of the lid pattern's top layer; sets or overrides lid.pattern_color."""
    pattern_colors: tuple[Color | str, ...] | list[Color | str] | None = None
    """Palette of colours for multi-colour lid patterns; sets or overrides lid.pattern_colors."""
    backing_pattern: PatternBuilder | PatternType | str | None = None
    """Backing lattice pattern on the underside of the lid behind top-layer inlays (defaults to HEX)."""
    color: Color | None = None
    """Body colour, as a :class:`pybosl2.Color` (webcolor names welcome).

    Used as the box's material colour on export and as its colour in
    :meth:`Project.show`. When unset, a preview assigns a stable pseudo-random
    hue derived from the label so adjacent boxes stay distinguishable; that
    fallback is view-time only and never reaches the exported geometry.
    """
    finger_holes: tuple[FingerHoleBuilder, ...] = ()
    """Finger holes on box exterior walls."""
    auto_finger_holes: bool = True
    """Let a lidless box cut its own default finger holes (FR-047).

    Only the no-lid and path types read this: when there are no explicit
    ``finger_holes``, they add a finger hole to each wall of their longer side,
    sized after the original. ``False`` opts out and leaves the walls plain.
    Lidded types ignore it.
    """
    compartments: tuple[CompartmentBuilder, ...] = ()
    """Interior compartments."""
    allocates: tuple[tuple[str, int], ...] = ()
    """Optional box-level ``((component_name, qty), ...)`` inventory allocations."""
    tilt_to_lift: bool = True
    """Subtle bottom rounding (wall_thickness) to rock box up for easy extraction."""
    keystone: bool = False
    """Make this the first-out box with extra clearance and a finger scoop."""
    ribbon_channel: bool | None = None
    """Cut bottom groove for lifting ribbon."""
    catch_type: CatchType | None = None
    """Lid retention mechanism — any CatchType enum member or None for type default (FR-099)."""
    catch_size: float | None = None
    """Primary dimension for the catch (bump radius, wedge depth, or loop size); None derives from wall thickness."""
    slide_catch_style: str = "front"
    """Style for CatchType.SLIDE_ACROSS ('front', 'card_library', or 'vertical')."""
    interlock_type: InterlockType | None = None
    """Horizontal interlock joint type (dovetail, magnet, clip, gridfinity, none) (FR-089, FR-102)."""
    interlock_clearance: float = 0.15
    """Fit clearance offset for interlocking joints in mm."""
    interlock_size: float | tuple[float, ...] | None = None
    """Dimensions of connector (e.g. magnet diameter/depth, dovetail tip/depth)."""
    interlock_sides: tuple[int | str, ...] | None = None
    """Specific outer sides or polygon facet indices carrying connectors; None = all or default."""
    polygon_sides: int | None = None
    """Number of sides for regular polygon box footprint (e.g. 6 for hexagon)."""
    polygon_apothem: float | None = None
    """Inradius (apothem = half flat-to-flat distance) in mm for regular polygon."""

    def __post_init__(self) -> None:
        """Reject bare strings where the API takes an enum.

        Type selections are enums throughout, so a stray ``"inside"`` or
        ``"round"`` is a mistake worth naming at construction rather than a
        silent no-match deep inside the geometry code.

        Raises:
            TypeError: If ``stackable``, ``magnet_type``, ``catch_type``, or ``interlock_type`` is not its enum.

        """
        if self.pack_rotation is not None and (
            len(self.pack_rotation) != 3
            or any(
                abs(a % 90.0) > 1e-6 and abs((a % 90.0) - 90.0) > 1e-6
                for a in self.pack_rotation
            )
        ):
            raise ValueError(
                f"Box '{self.label}': pack_rotation must be a 3-tuple of multiples of 90°; "
                f"got {self.pack_rotation!r}"
            )

        from pyboxbuilder.enums import HingeCatchType

        if isinstance(self.catch_type, HingeCatchType):
            coerced_ct = (
                CatchType.WEDGE
                if self.catch_type == HingeCatchType.RIDGE
                else CatchType(self.catch_type.value)
            )
            object.__setattr__(self, "catch_type", coerced_ct)

        for name, enum_cls in (
            ("stackable", StackableMode),
            ("stackable_shape", StackableShape),
            ("magnet_type", MagnetType),
            ("catch_type", CatchType),
            ("interlock_type", InterlockType),
        ):
            value = getattr(self, name)
            if value is not None and not isinstance(value, enum_cls):
                members = ", ".join(f"{enum_cls.__name__}.{m.name}" for m in enum_cls)
                raise TypeError(
                    f"Box '{self.label}': {name} must be a {enum_cls.__name__} "
                    f"({members}) or None; got {value!r}"
                )

        bt = getattr(self, "box_type", None)
        if self.stackable is not None and bt is not None:
            from pyboxbuilder.box.registry import (
                LATCH_STACKABLE_BOX_TYPES,
                LATCH_STACKABLE_MODES,
                STACKABLE_BOX_TYPES,
            )

            if self.stackable in LATCH_STACKABLE_MODES:
                if bt not in LATCH_STACKABLE_BOX_TYPES:
                    raise ValueError(
                        f"Box '{self.label}': stackable ({self.stackable.value!r}) is not supported "
                        f"for cylindrical twist-off BoxType.{bt.name}."
                    )
            else:
                if bt not in STACKABLE_BOX_TYPES:
                    allowed = ", ".join(
                        f"BoxType.{m.name}"
                        for m in sorted(STACKABLE_BOX_TYPES, key=lambda x: x.value)
                    )
                    raise ValueError(
                        f"Box '{self.label}': stackable ({self.stackable.value!r}) is not supported for "
                        f"BoxType.{bt.name} because its lid has downward walls/features and must be "
                        f"printed upside down on the build plate (use StackableMode.SLIDE_LATCH for "
                        f"side-wall push-up stacking latches). Supported passive stackable box types are: "
                        f"{allowed}."
                    )
                if bt == BoxType.INSET and self.catch_type not in (None, CatchType.NONE):
                    raise ValueError(
                        f"Box '{self.label}': stackable ({self.stackable.value!r}) is not supported for "
                        "BoxType.INSET when catch_type is enabled because the front catch adds downward "
                        "lid features that require printing the lid upside down (use "
                        "StackableMode.SLIDE_LATCH instead)."
                    )
        if self.pattern is not None:
            pat = self.pattern
            if isinstance(pat, str):
                pat = PatternType(pat.lower())
            if isinstance(pat, PatternType):
                from pyboxbuilder.lid.builder import PatternBuilder

                pat = PatternBuilder(type=pat)
            if self.lid is None:
                from pyboxbuilder.lid.builder import LidBuilder

                object.__setattr__(self, "lid", LidBuilder(pattern=pat))
            else:
                from dataclasses import replace

                object.__setattr__(self, "lid", replace(self.lid, pattern=pat))
        elif bt is not None:
            from pyboxbuilder.box.registry import LIDLESS_BOX_TYPES

            if bt not in LIDLESS_BOX_TYPES and bt != BoxType.SLEEVE_DRAWER and self.lid is None:
                from pyboxbuilder.lid.builder import LidBuilder, PatternBuilder

                object.__setattr__(self, "lid", LidBuilder(pattern=PatternBuilder(PatternType.HEX)))

        if self.pattern_color is not None and self.lid is not None:
            from dataclasses import replace

            pc = Color(self.pattern_color) if isinstance(self.pattern_color, str) else self.pattern_color
            object.__setattr__(self, "lid", replace(self.lid, pattern_color=pc))

        if self.pattern_colors is not None and self.lid is not None:
            from dataclasses import replace

            pcs = tuple(c if isinstance(c, Color) else Color(c) for c in self.pattern_colors)
            object.__setattr__(self, "lid", replace(self.lid, pattern_colors=pcs))

        if self.backing_pattern is not None and self.lid is not None:
            from dataclasses import replace

            object.__setattr__(self, "lid", replace(self.lid, backing_pattern=self.backing_pattern))

    def allocate(self, component: str | Any, count: int) -> BoxBuilder:
        """Allocate ``count`` pieces of ``component`` from the project inventory into this box."""
        comp_name = component.name if hasattr(component, "name") and not isinstance(component, str) else str(component)
        object.__setattr__(self, "allocates", (*self.allocates, (comp_name, int(count))))
        return self

    def store(
        self,
        component: Any,
        *,
        count: int | None = None,
        label: str | None = None,
        size: tuple[float, float] | None = None,
        slack: float | None = None,
        **kwargs: Any,
    ) -> CompartmentBuilder:
        """Store a declared :class:`GameComponent` in this box, deriving dimensions and SVG shape.

        Args:
            component: A :class:`GameComponent` returned by ``project.define_cards(...)``,
                ``project.define_piece(...)``, or ``project.define_tile(...)``.
            count: Number of pieces of ``component`` placed in this compartment.
                Defaults to ``component.count`` (the full count).
            label: Optional compartment label; defaults to ``component.name``.
            size: Optional explicit ``(W, L)`` compartment footprint in mm.
            slack: Optional clearance slack for cards (defaults to ``CARD_SLACK_MM``).
            **kwargs: Forwarded to :meth:`cards` or :meth:`compartment`.

        Returns:
            The registered :class:`CompartmentBuilder`.

        """
        qty = component.count if count is None else int(count)
        comp_label = label or component.name
        if component.kind == "cards":
            card_sz = size or component.footprint
            if card_sz is None:
                raise ValueError(
                    f"Cannot store card component {component.name!r} without size=(W, L)"
                )
            orientation = getattr(component, "card_orientation", "flat")
            if orientation in ("vertical", "angled"):
                import math

                s = CARD_SLACK_MM if slack is None else float(slack)
                tilt = float(getattr(component, "card_tilt_angle", 0.0))
                if orientation == "angled" and tilt == 0.0:
                    tilt = float(getattr(self, "card_tilt_angle", 20.0)) or 20.0
                rad = math.radians(tilt)
                cw, ch = float(card_sz[0]), float(card_sz[1])
                t = component.thickness if component.thickness is not None else CARD_THICKNESS_MM
                req_len = qty * t / math.cos(rad) + ch * math.sin(rad)
                req_h = ch * math.cos(rad)
                well_size = size or (cw + s, req_len + s)
                comp_kwargs_v: dict[str, Any] = {
                    "size": well_size,
                    "depth": kwargs.pop("depth", req_h + s),
                    "is_card": True,
                    "count": qty,
                    "component": component.name,
                    **kwargs,
                }
                return self.compartment(comp_label, **comp_kwargs_v)
            card_kwargs: dict[str, Any] = {
                "count": qty,
                "size": card_sz,
                "thickness": component.thickness if component.thickness is not None else CARD_THICKNESS_MM,
                "component": component.name,
                **kwargs,
            }
            if slack is not None:
                card_kwargs["slack"] = slack
            return self.cards(comp_label, **card_kwargs)

        comp_kwargs: dict[str, Any] = {
            "count": qty,
            "component": component.name,
            **kwargs,
        }
        if size is not None:
            comp_kwargs["size"] = size
        elif component.footprint is not None and not component.bulk and component.svg is not None:
            comp_kwargs["size"] = component.footprint
        if component.svg is not None and not component.bulk and "shape_file" not in comp_kwargs:
            comp_kwargs["shape_file"] = component.svg
        if "holds_pieces" not in comp_kwargs and component.bulk:
            comp_kwargs["holds_pieces"] = True
        if "depth" not in comp_kwargs and not component.bulk:
            sh = component.stack_height(qty)
            if sh is not None:
                comp_kwargs["depth"] = sh
        return self.compartment(comp_label, **comp_kwargs)

    def well(
        self,
        component: Any,
        *,
        count: int = 1,
        offset: tuple[float, float] = (0.0, 0.0),
        size: tuple[float, float] | None = None,
        depth: float | None = None,
        rotation: float = 0.0,
        label: str | None = None,
        **kwargs: Any,
    ) -> CompartmentElement:
        """Build a :class:`CompartmentElement` pocket directly from a :class:`GameComponent`.

        Uses the component's SVG silhouette (if ``component.svg`` is set), circle
        (if ``component.diameter`` is set), or rectangle (from ``component.size``),
        automatically populates ``depth``, ``component``, and ``count``.
        """
        from pyboxbuilder.compartments.element import CompartmentElement
        from pyboxbuilder.enums import ElementShape

        elem_size = size or component.footprint
        if elem_size is None:
            raise ValueError(
                f"Cannot create well for {component.name!r}: declare size=(W, L) or diameter= on the component"
            )
        if component.svg is not None:
            shape = ElementShape.SVG
            shape_file: str | None = component.svg
        elif component.diameter is not None:
            shape = ElementShape.CIRCLE
            shape_file = None
        else:
            shape = ElementShape.RECT
            shape_file = None

        elem_depth = depth if depth is not None else component.stack_height(count)
        return CompartmentElement(
            shape=shape,
            size=elem_size,
            offset=offset,
            depth=elem_depth,
            rotation=rotation,
            shape_file=shape_file,
            label=label or component.name,
            component=component.name,
            count=count,
            **kwargs,
        )

    def compartment(
        self,
        label: str,
        *,
        size: tuple[float, float] | None = None,
        width_ratio: float | None = None,
        length_ratio: float | None = None,
        depth: float | None = None,
        holds_pieces: bool = False,
        rounded_corners: float = 0.0,
        cut: Cut | FingerCut | None = None,
        no_rotate: bool = False,
        is_card: bool = False,
        shape_file: str | None = None,
        position: tuple[float, float] | None = None,
        elements: tuple[CompartmentElement, ...] = (),
        element_margin: float = 0.0,
        growable: bool = False,
        count: int | None = None,
        component: str | Any | None = None,
        allocates: Mapping[str, int] | Sequence[tuple[str, int]] | None = None,
    ) -> CompartmentBuilder:
        """Add a compartment to this box.

        Args:
            label: The well's name, used in the layout guide and in errors.
            size: Its ``(width, length)`` footprint in mm. ``None`` fills
                whatever the box has left — the common case of one well and one
                box, where the arithmetic is the library's to do (FR-000).
            width_ratio: Its share of the room the wells have across the box,
                as an alternative to an absolute width.
            length_ratio: The same along the box.
            depth: How deep the well is cut. ``None`` runs it to the floor.
            holds_pieces: Declare this a tray for loose pieces, so its corners
                and floor round to ``depth × 2/3`` and a finger can sweep a
                piece up and out (FR-044f). Off means square, which is what a
                card slot or a silhouette wants.
            rounded_corners: An explicit corner radius, for the rare well whose
                curve is not the one `holds_pieces` derives.
            cut: How its contents come out — a :class:`FingerCut` for "this
                kind, everything else derived", a :class:`Cut` when something
                needs saying, or ``None`` for no cut at all (FR-006).
            no_rotate: Keep the well's orientation through the layout.
            is_card: Whether this well holds cards (FR-068).
            shape_file: An SVG whose outline the well is cut to.
            position: An explicit ``(x, y)`` in the interior frame, instead of
                letting the layout place it.
            elements: Individual piece pockets making up an element pack.
            element_margin: Clearance around an element pack's bounding box.
            growable: Whether this well expands proportionally into leftover row width.
            count: Optional explicit count of game pieces stored in this well.
            component: Optional declared inventory component name stored in this well.
            allocates: Optional mapping or pairs of ``(component_name, qty)`` allocated from the project inventory.

        Returns:
            The :class:`CompartmentBuilder` that was added, already registered
            on the box.

        """
        from pyboxbuilder.compartments.builder import CompartmentBuilder

        norm_allocates: tuple[tuple[str, int], ...] = ()
        if allocates is not None:
            if isinstance(allocates, Mapping):
                norm_allocates = tuple((str(k), int(v)) for k, v in allocates.items())
            else:
                norm_allocates = tuple((str(k), int(v)) for k, v in allocates)

        comp_name: str | None = (
            component.name
            if component is not None and hasattr(component, "name") and not isinstance(component, str)
            else component
        )
        cb = CompartmentBuilder(
            label=label,
            size=size,
            width_ratio=width_ratio,
            length_ratio=length_ratio,
            depth=depth,
            holds_pieces=holds_pieces,
            rounded_corners=rounded_corners,
            cut=Cut.of(cut),
            no_rotate=no_rotate,
            is_card=is_card,
            shape_file=shape_file,
            position=position,
            elements=elements,
            element_margin=element_margin,
            growable=growable,
            count=count,
            component=comp_name,
            allocates=norm_allocates,
        )
        object.__setattr__(self, "compartments", (*self.compartments, cb))
        if (
            (is_card or any(w in label.lower() for w in ("card", "deck")))
            and hasattr(self, "lid_slide_axis")
            and getattr(self, "lid_slide_axis", None) is None
        ):
            ref_size: tuple[float, float] | None = None
            if size is not None:
                ref_size = size
            elif (
                self.size is not None
                and self.size[0] is not None
                and self.size[1] is not None
            ):
                ref_size = (self.size[0], self.size[1])
            if ref_size is not None:
                axis = "x" if ref_size[0] > ref_size[1] else "y"
                object.__setattr__(self, "lid_slide_axis", axis)
        return cb

    def cards(
        self,
        label: str,
        *,
        count: int | None = None,
        size: tuple[float, float] | Any,
        thickness: float | None = None,
        slack: float | None = None,
        sleeved: bool = False,
        sleeve: Any = None,
        orientation: str = "flat",
        tilt_angle: float = 0.0,
        cut: Cut | FingerCut | None = FingerCut.THROUGH_FLOOR,
        no_rotate: bool = True,
        **kwargs: Any,
    ) -> CompartmentBuilder:
        """Add a well sized to hold a stack or row of cards (no inventory required).

        A card box is described by what goes in it — how many cards, how big —
        and every dimension of the well follows from that. Works identically
        whether or not the project declares a formal component inventory.

        Args:
            label: The well's name.
            count: How many cards the well holds. ``None`` fills the whole
                interior depth — the common case of one deck in a box that
                holds nothing else (FR-000).
            size: The card's ``(width, length)`` in mm, or a
                :class:`~pyboxbuilder.helpers.CardSize` enum value.
            thickness: One card's thickness in mm (defaults to ``CARD_THICKNESS_MM``
                or the sleeve's card thickness when sleeved).
            slack: Clearance added around the stack, so the cards go in and come
                out without being pinched (defaults to ``CARD_SLACK_MM``).
            sleeved: When ``True``, automatically expand ``size`` and ``thickness``
                for protective card sleeves via :func:`~pyboxbuilder.sleeves.resolve_sleeved_card`.
            sleeve: Optional :class:`~pyboxbuilder.sleeves.Sleeve`,
                :class:`~pyboxbuilder.helpers.SleeveType`, SKU, brand, or grade.
                Passing any sleeve (other than ``SleeveType.UNSLEEVED``) implies ``sleeved=True``.
            orientation: Card storage orientation (``"flat"``, ``"vertical"``, or ``"angled"``).
            tilt_angle: Tilt angle from vertical in degrees when ``orientation="angled"``.
            cut: How the stack is got out. A stack that fills its well leaves no
                side for a finger, so the default is a hole through the base for
                a thumb to push up through (FR-060). Ignored for vertical/angled
                rows unless explicitly supplied.
            no_rotate: Prevent compartment rotation so the cards' short and long
                edges maintain their defined orientation (FR-068).
            **kwargs: Any other :meth:`compartment` keyword.

        Returns:
            The :class:`CompartmentBuilder` that was added.

        Raises:
            ValueError: If ``count`` is not positive or ``orientation`` is invalid.

        """
        from pyboxbuilder.helpers import CardSize, SleeveType

        if count is not None and count <= 0:
            raise ValueError(f"card count must be > 0; got {count}")
        if orientation not in ("flat", "vertical", "angled"):
            raise ValueError(
                f"card orientation must be 'flat', 'vertical', or 'angled'; got {orientation!r}"
            )
        if not (0.0 <= tilt_angle < 60.0):
            raise ValueError(f"card tilt_angle must be in [0, 60); got {tilt_angle}")

        base_size: tuple[float, float] = (
            size.value if isinstance(size, CardSize) else (float(size[0]), float(size[1]))
        )
        eff_size = base_size
        eff_thickness = CARD_THICKNESS_MM if thickness is None else float(thickness)
        eff_slack = CARD_SLACK_MM if slack is None else float(slack)

        if isinstance(sleeve, SleeveType):
            if thickness is None:
                eff_thickness = sleeve.card_thickness
            if slack is None:
                eff_slack = sleeve.footprint_margin
        elif sleeved or sleeve is not None:
            from pyboxbuilder.sleeves import resolve_sleeved_card

            raw_t = 0.35 if thickness is None else float(thickness)
            eff_size, eff_thickness, _ = resolve_sleeved_card(base_size, raw_t, sleeve=sleeve)

        if orientation in ("vertical", "angled"):
            import math

            tilt = float(tilt_angle)
            if orientation == "angled" and tilt == 0.0:
                tilt = float(getattr(self, "card_tilt_angle", 20.0)) or 20.0
            rad = math.radians(tilt)
            cw, ch = eff_size
            req_h = ch * math.cos(rad)
            if count is not None:
                req_len = count * eff_thickness / math.cos(rad) + ch * math.sin(rad)
                well_size: tuple[float, float] = (cw + eff_slack, req_len + eff_slack)
            else:
                well_size = (cw + eff_slack, ch * math.sin(rad) + 20.0 + eff_slack)
            well_cut = None if cut == FingerCut.THROUGH_FLOOR else cut
            return self.compartment(
                label,
                size=well_size,
                depth=req_h + eff_slack,
                cut=well_cut,
                no_rotate=no_rotate,
                is_card=True,
                count=count,
                **kwargs,
            )

        depth = None if count is None else count * eff_thickness + eff_slack
        if hasattr(self, "lid_slide_axis") and getattr(self, "lid_slide_axis", None) is None:
            axis = "x" if eff_size[0] > eff_size[1] else "y"
            object.__setattr__(self, "lid_slide_axis", axis)
        return self.compartment(
            label,
            size=(eff_size[0] + eff_slack, eff_size[1] + eff_slack),
            depth=depth,
            cut=cut,
            no_rotate=no_rotate,
            is_card=True,
            count=count,
            **kwargs,
        )

    def finger_hole(
        self,
        side: ScoopSide,
        *,
        width: float = DEFAULT_FINGER_WIDTH_MM,
        depth: float | None = None,
        offset: float = 0.0,
        base_radius: float | None = None,
        mouth_flare: float | None = None,
        roll_rise: float | None = None,
        face_fillet: float | None = None,
        radius: float | None = None,
    ) -> FingerHoleBuilder:
        """Add a finger hole to one of this box's exterior walls (FR-006).

        The hole hangs from the top of the **interior** (FR-064) — not from
        the outer rim, which on a lidded box is a lid band above it — so a
        finger reaches in over the wall rather than through its middle. It is
        cut with the same smoothing as a compartment scoop: a mouth rolled
        into the wall's top and a fillet where it emerges on each face.

        Args:
            side: Which exterior wall to cut.
            width: The cut's full width in mm; 28mm is adult fingertip sizing.
            base_radius: How the base curves into the sides. ``None`` takes
                **half the width**, which makes the base one round curve rather
                than a flat pan (FR-054); it is independent of the width
                (FR-055), so a narrow grip can still have a fully round base
                and a wide one a tight-cornered base.
            mouth_flare: How far the mouth rolls out at the rim; ``None`` uses
                3mm.
            face_fillet: The roundover where the cut emerges on a face;
                ``None`` uses ``wall_thickness / 2``, the largest the wall has
                room for.
            radius: **Deprecated.** The same measurement as `width`, halved.
                Two names for one dimension, one of them half the other, is a
                foot-gun in a signature this size; `width` is what the
                requirements state (FR-051). Passing it still works and warns.
            depth: How far the cut reaches below the wall's top, measured to
                the deepest point of the material it removes (FR-006b).
                ``None`` uses the radius. Capped at the interior depth so the
                cut cannot open the box's base.
            offset: Shift along the wall from its midpoint, in mm.
            roll_rise: How far the mouth roll reaches down. ``None`` derives it
                from the flare. The fourth of the numbers that define the
                outline (FR-051): width and gentleness are separate, so a
                shallow wall can take a gentler curve without a wider mouth.

        Returns:
            The :class:`FingerHoleBuilder` that was added, so it can be
            inspected; it is already registered on the box.

        Raises:
            TypeError: If ``side`` is not a :class:`ScoopSide`.
            ValueError: If ``radius`` or ``depth`` is not positive.

        """
        if radius is not None:
            import warnings

            warnings.warn(
                "finger_hole(radius=...) is deprecated; pass width= instead, "
                "which is twice it and is what the requirements state.",
                DeprecationWarning, stacklevel=2,
            )
            width = radius * 2.0
        hole = FingerHoleBuilder(
            side=side,
            width=width,
            base_radius=base_radius,
            depth=depth,
            offset=offset,
            mouth_flare=mouth_flare,
            face_fillet=face_fillet,
            roll_rise=roll_rise,
        )
        object.__setattr__(self, "finger_holes", (*self.finger_holes, hole))
        return hole

    def interlocking(
        self,
        interlock_type: InterlockType = InterlockType.DOVETAIL,
        *,
        clearance: float = 0.15,
        size: float | tuple[float, ...] | None = None,
        sides: tuple[int | str, ...] | None = None,
    ) -> BoxBuilder:
        """Enable horizontal interlocking for this box (FR-102)."""
        object.__setattr__(self, "interlock_type", interlock_type)
        object.__setattr__(self, "interlock_clearance", clearance)
        if size is not None:
            object.__setattr__(self, "interlock_size", size)
        if sides is not None:
            object.__setattr__(self, "interlock_sides", sides)
        return self

    def polygon(
        self,
        sides: int,
        *,
        apothem: float | None = None,
        diameter: float | None = None,
        radius: float | None = None,
    ) -> BoxBuilder:
        """Configure this box with a regular polygon footprint (FR-102)."""
        if sides < 3:
            raise ValueError(f"Regular polygon must have at least 3 sides; got {sides}")
        ap = apothem
        if ap is None:
            if diameter is not None:
                ap = diameter / 2.0
            elif radius is not None:
                import math

                ap = radius * math.cos(math.pi / sides)
        object.__setattr__(self, "polygon_sides", sides)
        object.__setattr__(self, "polygon_apothem", ap)
        return self


@dataclass(frozen=True)
class SlidingLidFields:
    """Fields every sliding-lid builder carries (FR-002e5).

    Mixed into the sliding types rather than added to :class:`BoxBuilder`,
    because on a lid that lifts off they would be three settings that do
    nothing — and a field the geometry never reads is a defect, not a
    placeholder (FR-000f).
    """

    lid_slide_axis: str | None = None
    """Which axis the lid slides along: 'x', 'y', or None (derives along length)."""
    fingernail_catch: bool | None = None
    """Cut the dish a nail starts the lid with; ``None`` means yes.

    Set ``False`` for a lid opened some other way — one behind a latch, or one
    whose face is given over to something the dish would interrupt."""
    fingernail_radius: float | None = None
    """Radius of the dish's opening, in mm.

    ``None`` derives it from the lid — a sixth of its width across the slide —
    so a token lid and a card lid both get a dish in proportion to them."""
    fingernail_depth: float | None = None
    """How deep the dish is sunk, in mm.

    ``None`` uses half the lid's thickness, and anything deeper is clamped to
    that: the lid has to keep a plate's worth of material under the dish."""


@dataclass(frozen=True)
class Cut:
    """How a compartment gets its contents out (FR-006, FR-060).

    One record rather than a flag to turn a cut on, a second to choose which
    kind, a third for the side and half a dozen loose measurements. Those were
    four separate decisions spread across a fifteen-parameter call, and two of
    them meant the same thing: `finger_scoop=True, finger_cut=SCOOP` said
    "cut one" twice.

    Every measurement is ``None`` for "derive it", because the right value
    depends on the well's own proportions and on the box's wall — which the
    builder knows and the person describing a game does not (FR-000, FR-059).

    Typical use is the shorthand::

        box.compartment("Cards", size=..., depth=..., cut=FingerCut.THROUGH_FLOOR)

    and the record itself only when something needs saying::

        cut=Cut.scoop(side=ScoopSide.LEFT, width=30)
    """

    kind: FingerCut = FingerCut.THROUGH_FLOOR
    """Which cut. A hole through the base for a stack, a side dip for loose
    pieces (:class:`FingerCut`)."""
    side: ScoopSide | None = None
    """Which wall it goes in. ``None`` derives it — the shorter wall, or a
    sliding lid's exit wall (FR-068/b6)."""
    width: float | None = None
    """How wide the cut is. ``None`` uses a fingertip."""
    depth: float | None = None
    """How far down it reaches, measured to the deepest point of the material
    it removes (FR-006b). ``None`` runs it to the well's floor."""
    offset: float = 0.0
    """Shift along the wall from its midpoint, in mm."""
    base_radius: float | None = None
    """How the base curves into the sides; ``None`` derives it (FR-054)."""
    mouth_flare: float | None = None
    """How far the mouth rolls out at the rim; ``None`` derives it."""
    roll_rise: float | None = None
    """How far that roll reaches down — its gentleness (FR-057)."""
    face_fillet: float | None = None
    """The roundover where the cut emerges on a face; ``None`` uses half the
    wall."""

    @classmethod
    def scoop(cls, **fields: Any) -> Cut:
        """Return a dip in the side of the well, leaving its base solid."""
        return cls(kind=FingerCut.SCOOP, **fields)

    @classmethod
    def through_floor(cls, **fields: Any) -> Cut:
        """Return a hole through the box's base, for a well something is stacked in."""
        return cls(kind=FingerCut.THROUGH_FLOOR, **fields)

    @classmethod
    def of(cls, value: Cut | FingerCut | None) -> Cut | None:
        """Normalise what a caller passed as `cut=` into a record or ``None``.

        The enum on its own is the common case and reads better at a call site
        than a constructor does, so it is accepted as shorthand for "this kind,
        everything else derived".
        """
        if value is None or isinstance(value, cls):
            return value
        if isinstance(value, FingerCut):
            return cls(kind=value)
        raise TypeError(
            f"cut must be a Cut, a FingerCut or None; got {value!r}"
        )


@dataclass(frozen=True)
class FingerHoleBuilder:
    """A finger hole on a box's exterior wall (FR-006).

    Cut with the same builder as a compartment's wall scoop, so it gets the
    same mouth flare and face fillets: see
    :func:`pyboxbuilder.compartments.finger_cuts.build_wall_scoop`.

    The field names are the ones the requirements use and the ones
    :meth:`BoxBuilder.finger_hole` takes — `width`, `base_radius`,
    `mouth_flare`, `face_fillet` (FR-006a). They were `radius`,
    `bottom_radius`, `rounding_radius` and `rounding_edge` here, so every
    number in a finger cut had two names and one of the pairs differed by a
    factor of two, which is the pair a reader is most likely to conflate.
    """

    side: ScoopSide
    """Which exterior wall the hole is cut through."""
    width: float = DEFAULT_FINGER_WIDTH_MM
    """The cut's full width in mm — how much finger goes in (FR-051)."""
    base_radius: float | None = None
    """How the base curves into the sides; ``None`` uses half the width.

    Independent of the width (FR-055), and **kept** rather than shrunk to fit
    (FR-054): where the depth cannot hold the circle the mouth's roll gives
    first, and the straight run between the two circles absorbs the rest.
    """
    depth: float | None = None
    """How far down from the interior's top the cut reaches.

    ``None`` uses half the width, which is how the original sizes it: the
    height of a finger cut follows the finger, not the wall. A fixed default
    made every hole a shallow nick regardless of how big a finger it was cut
    for.
    """
    offset: float = 0.0
    """Shift along the wall from its midpoint, in mm."""
    mouth_flare: float | None = None
    """Mouth flare where the cut meets the rim; ``None`` uses the default 3mm."""
    face_fillet: float | None = None
    """Fillet where the cut emerges on a face; ``None`` uses ``wall_thickness / 2``."""
    roll_rise: float | None = None
    """How far the mouth roll reaches down; ``None`` derives it from the flare.

    The gentleness of the curve, as against `mouth_flare`'s width of it
    (FR-051/FR-057). Settable because on a shallow wall the rise is the only
    one of the two that can give: there is height to spare for the curve and no
    width to spare for the mouth."""

    @property
    def radius(self) -> float:
        """Half the width — the throat radius the geometry is swept around."""
        return self.width / 2.0

    def __post_init__(self) -> None:
        """Validate the hole.

        Raises:
            TypeError: If ``side`` is not a :class:`ScoopSide` — a bare string
                would silently match no wall.
            ValueError: If ``width`` or ``depth`` is not positive.

        """
        if not isinstance(self.side, ScoopSide):
            sides = ", ".join(f"ScoopSide.{m.name}" for m in ScoopSide)
            raise TypeError(f"finger hole side must be a ScoopSide ({sides}); got {self.side!r}")
        if self.width <= 0:
            raise ValueError(f"finger hole width must be > 0; got {self.width}")
        if self.depth is not None and self.depth <= 0:
            raise ValueError(f"finger hole depth must be > 0; got {self.depth}")
