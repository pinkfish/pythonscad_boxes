#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""18Cuba board game organizer.

BoardGameGeek: https://boardgamegeek.com/boardgame/355736/18cuba
Rulebook: https://boardgamegeek.com/filepage/271493/english-rules-of-18cuba
Ports examples/18cuba.scad to the pyboxbuilder Project API.
Organizes train cards, company stock share certificates, money slipovers,
hex track tiles, and tokens with automated spacers.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
sys.path.insert(0, str(ROOT))
for _sp in ROOT.glob(".venv/lib/*/site-packages"):
    sys.path.insert(0, str(_sp))
for _sp in ROOT.glob("venv/*/lib/*/site-packages"):
    sys.path.insert(0, str(_sp))

from pyboxbuilder import (
    BoxType,
    Color,
    CompartmentElement,
    ElementShape,
    FingerCut,
    LabelFinial,
    LabelMode,
    LabelShape,
    LidBuilder,
    PatternBuilder,
    PatternType,
    Project,
    finger_bite,
    run,
)

ASSETS = (
    Path(__file__).resolve().parent / "assets"
    if "__file__" in globals()
    else ROOT / "boxes" / "18_cuba" / "assets"
)

# ── Box & Board Dimensions ────────────────────────────────────────
box_width = 225.0
box_length = 314.0
box_height = 68.0

box_hexes = 20.0
total_board_thickness = 26.0
board_thickness = total_board_thickness + box_hexes  # 46.0mm
usable_height = box_height - board_thickness         # 22.0mm (rest_height in .scad)

wall_thickness = 1.5
floor_thickness = 0.8
lid_thickness = 0.8

# ── Card & Token Dimensions ───────────────────────────────────────
train_card_width = 40.0
train_card_length = 60.0
money_width = 46.0
money_length = 90.0

tray_height = usable_height / 2.0                          # 11.0mm
tray_width = box_width - 1.0                               # 224.0mm (spans across the 225mm box width)

money_box_len = money_length + wall_thickness * 4.0        # 96.0mm
train_box_len = train_card_length + wall_thickness * 4.0   # 66.0mm
rest_section_len = box_length - train_box_len * 2.0 - money_box_len - 1.0  # 85.0mm

project = Project(
    "18Cuba",
    game_box_size=(box_width, box_length, box_height),
    wall_thickness=wall_thickness,
    floor_thickness=floor_thickness,
    lid_thickness=lid_thickness,
    clearance_slack=0.0,
    board_thickness=board_thickness,
    generate_spacers=True,
    export_backend="sdf",
    sdf_res=6,
)

# ── Game Component Inventory (with physical specs & SVG shapes) ───
project.define_piece("Paper Banknotes", 200, size=(money_width, money_length), bulk=True)
project.define_cards(
    "Train Cards",
    36,
    size=(train_card_width, train_card_length),
    thickness=0.35,
    svg=ASSETS / "train_icon.svg",
)
project.define_cards(
    "Wagon Cards",
    18,
    size=(train_card_width, train_card_length),
    thickness=0.35,
    svg=ASSETS / "wagon_icon.svg",
)
project.define_cards("Corporate Share Cards", 82, size=(train_card_width, train_card_length), thickness=0.35)
project.define_cards("Help & Commissioner Cards", 12, size=(train_card_width, train_card_length), thickness=0.35)
project.define_cards("Concession Cards", 6, size=(train_card_width, train_card_length), thickness=0.35)
project.define_piece("Minor Company Tokens", 30, diameter=15.0, thickness=5.0, bulk=True)
project.define_piece("Rail Pieces", 3, size=(5.0, 25.0, 5.0), bulk=True)
project.define_piece("Major Company Tokens", 48, diameter=15.0, thickness=5.0, bulk=True)
project.define_piece("Ferrocarril Central & Yellow Tokens", 17, diameter=15.0, thickness=5.0, bulk=True)
project.component("Folded Game Boards", 1, kind="board")
for _tile_name, _tile_qty in [
    ("Yellow Track Hex Tiles", 45),
    ("Green Track Hex Tiles", 47),
    ("Brown Track Hex Tiles", 25),
    ("Grey Track Hex Tiles", 6),
    ("Red Track Hex Tile", 1),
]:
    project.define_tile(_tile_name, _tile_qty, bulk=True)

project.board(
    "Game Boards & Hex Track Trays",
    size=(box_width, box_length, board_thickness),
    position=(0.0, 0.0, usable_height),
    count=2,
    notes="Folded game boards (26mm) and factory hex track tile trays (20mm) atop insert",
    allocates={
        "Folded Game Boards": 1,
        "Yellow Track Hex Tiles": 45,
        "Green Track Hex Tiles": 47,
        "Brown Track Hex Tiles": 25,
        "Grey Track Hex Tiles": 6,
        "Red Track Hex Tile": 1,
    },
)

CUBA_PATTERN = PatternBuilder(PatternType.CHEVRON)
CUBA_FONT = "Georgia:style=Bold"


def _lid(
    text: str,
    frame_color: str,
    *,
    logo: str | None = None,
    logo_size_mm: float = 16.0,
) -> LidBuilder:
    return LidBuilder(
        text=text,
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.CORNER_STUD,
        label_finial=LabelFinial.SPEAR,
        font=CUBA_FONT,
        pattern=CUBA_PATTERN,
        text_color=Color("white"),
        frame_color=Color(frame_color),
        logo=logo,
        logo_color=Color("white") if logo else None,
        logo_position="left",
        label_logo_size_mm=logo_size_mm if logo else None,
    )


# ── 1. Money Boxes (2 full-width stacked boxes, 4 denoms each) ────
for i in range(2):
    m_box = project.box(
        BoxType.SLIPOVER,
        f"MoneyBox_{i + 1}",
        size=(tray_width, money_box_len, tray_height),
        lid=_lid(
            "18Cuba",
            "gold",
            logo=str(ASSETS / "coin.svg"),
            logo_size_mm=16.0,
        ),
    )
    for slot in range(4):
        m_box.compartment(
            f"Denom_{slot + 1}",
            width_ratio=0.25,
            is_card=True,
            cut=FingerCut.THROUGH_FLOOR,
            component="Paper Banknotes",
            count=25,
        )

# ── Interior Geometry Helpers (from 18_cuba.scad) ─────────────────
token_diameter = 15.0
token_thin_thickness = 5.0
rail_thickness = 5.0
rail_length = 25.0

# Slipover lid walls narrow interior by ~4.9mm for wall_thickness=1.5mm
slip_train_inner_l = 61.1
slip_large_inner_l = 80.1
train_inner_h = tray_height - floor_thickness - lid_thickness  # 9.0mm
large_body_h = 10.5
large_inner_h = large_body_h - floor_thickness                 # 9.5mm (lower tier inside 22mm slipover lid)
inside_tray_w = tray_width - 2.4                               # 221.6mm (fits inside LargeTokensBox sleeve)
inside_tray_l = rest_section_len - 2.4                         # 82.6mm
inside_tray_h = 10.0                                           # sits at z=10.5..20.5 inside 22mm lid
inside_wall = 1.2
inside_inner_w = inside_tray_w - inside_wall * 2.0             # 219.2mm
inside_inner_l = inside_tray_l - inside_wall * 2.0             # 80.2mm
inside_inner_h = inside_tray_h - floor_thickness               # 9.0mm (NO_LID drop-in tray)


def _train_slot_elements(slot_idx: int) -> tuple[CompartmentElement, ...]:
    """One train or wagon card pocket (41.4 x 60.5mm) with its flush floor icon inlay."""
    slot_w = 41.4
    slot_l = train_card_length + 0.5  # 60.5mm
    is_train = slot_idx < 3
    icon_svg = str(ASSETS / ("train_icon.svg" if is_train else "wagon_icon.svg"))
    icon_w, icon_l = 18.0, 30.0
    return (
        CompartmentElement(
            shape=ElementShape.RECT,
            size=(slot_w, slot_l),
            offset=(0.0, 0.0),
            depth=train_inner_h,
            pull_out=False,
            label=f"TrainPocket_{slot_idx + 1}",
        ),
        CompartmentElement(
            shape=ElementShape.SVG,
            shape_file=icon_svg,
            size=(30.0, 18.0),
            rotation=90.0,
            offset=((slot_w - icon_w) / 2.0, (slot_l - icon_l) / 2.0),
            depth=0.4,
            z_offset=0.0,
            color="black",
            pull_out=False,
            label=f"{'Train' if is_train else 'Wagon'}Inlay_{slot_idx + 1}",
        ),
    )


def _last_box_elements() -> tuple[CompartmentElement, ...]:
    """LastBox: Concession pocket, 30 smooth minor/machine token wells with logos, and rail well."""
    elems: list[CompartmentElement] = []
    label_depth = 0.4
    deck_label_z = train_inner_h - label_depth

    # 1. Concession card pocket (40 x 60mm, full depth) with 16mm base push-out hole & floor label
    elems.append(
        CompartmentElement(
            shape=ElementShape.RECT,
            size=(train_card_width, train_card_length),
            offset=(0.5, 0.5),
            depth=train_inner_h,
            pull_out=False,
            push_hole_diameter=16.0,
            push_hole_offset=(0.0, -14.0),
            label="ConcessionCards",
        )
    )
    elems.append(
        CompartmentElement(
            shape=ElementShape.TEXT,
            shape_file="Concession",
            size=(34.0, 6.0),
            offset=(0.5 + (train_card_width - 34.0) / 2.0, 42.0),
            depth=label_depth,
            z_offset=0.0,
            color="#ffffff",
            pull_out=False,
            label="ConcessionLabel",
        )
    )

    # 2. 30 circular minor/machine token wells (d=15.5mm, depth=5.5mm, smooth rounded floor)
    #    paired with smooth spherical finger scoops and official 18Cuba company/machine logos.
    tok_d = token_diameter + 0.5  # 15.5mm
    tok_r = tok_d / 2.0
    tok_depth = token_thin_thickness + 0.5  # 5.5mm
    tok_z = train_inner_h - tok_depth       # 3.5mm
    bite_d = 12.0
    pitch = 15.8
    row_cys = (8.5, 30.5, 52.5)
    col_cxs: list[float] = []
    for i in range(10):
        cx = 42.5 + tok_r + pitch * i
        col_cxs.append(cx)
        for r_idx in (0, 1):
            cy = row_cys[r_idx]
            elems.append(
                CompartmentElement(
                    shape=ElementShape.CIRCLE,
                    size=(tok_d, tok_d),
                    offset=(cx - tok_r, cy - tok_r),
                    depth=tok_depth,
                    z_offset=tok_z,
                    bottom_rounding=1.2,
                    pull_out=False,
                    label=f"MinorToken_{r_idx}_{i}",
                )
            )
        # Row 2 (i > 7 shifts by +1 slot matching last_i in .scad)
        last_i = i + 1 if i > 7 else i
        cx2 = 42.5 + tok_r + pitch * last_i
        elems.append(
            CompartmentElement(
                shape=ElementShape.CIRCLE,
                size=(tok_d, tok_d),
                offset=(cx2 - tok_r, row_cys[2] - tok_r),
                depth=tok_depth,
                z_offset=tok_z,
                bottom_rounding=1.2,
                pull_out=False,
                label=f"MinorToken_2_{i}",
            )
        )
        # Smooth spherical finger scoops (front edge, middle between row 1 & 2, back edge)
        elems.append(
            finger_bite(
                (cx, bite_d / 2.0),
                diameter=bite_d,
                depth=tok_depth,
                z_offset=tok_z,
                spherical=True,
                label=f"MinorBiteFront_{i}",
            )
        )
        elems.append(
            finger_bite(
                (cx, 41.5),
                diameter=bite_d,
                depth=tok_depth,
                z_offset=tok_z,
                spherical=True,
                label=f"MinorBiteMid_{i}",
            )
        )
        elems.append(
            finger_bite(
                (cx2, slip_train_inner_l - bite_d / 2.0),
                diameter=bite_d,
                depth=tok_depth,
                z_offset=tok_z,
                spherical=True,
                label=f"MinorBiteBack_{i}",
            )
        )

    # Official 18Cuba minor company & machine logos along the clear deck band between row 0 & 1
    band_y = 19.5
    minor_logos: tuple[tuple[str, str, tuple[int, ...], float, float], ...] = (
        ("HG", str(ASSETS / "minor_hg.svg"), (0,), 9.5, 4.8),
        ("JU", str(ASSETS / "minor_ju.svg"), (1,), 9.5, 4.8),
        ("HY", str(ASSETS / "minor_hy.svg"), (2,), 9.5, 4.8),
        ("DQ", str(ASSETS / "minor_dq.svg"), (3,), 9.5, 4.8),
        ("CO", str(ASSETS / "minor_co.svg"), (4,), 9.5, 4.8),
        ("SB", str(ASSETS / "minor_sb.svg"), (5,), 9.5, 4.8),
        ("M20", str(ASSETS / "machine_20.svg"), (6, 7), 11.0, 5.2),
        ("M40", str(ASSETS / "machine_40.svg"), (8, 9), 11.0, 5.2),
    )
    for code, svg_path, cols, lw, lh in minor_logos:
        grp_cx = sum(col_cxs[c] for c in cols) / len(cols)
        elems.append(
            CompartmentElement(
                shape=ElementShape.SVG,
                shape_file=svg_path,
                size=(lw, lh),
                offset=(grp_cx - lw / 2.0, band_y - lh / 2.0),
                depth=label_depth,
                z_offset=deck_label_z,
                color="#ffffff",
                pull_out=False,
                label=f"MinorLogo_{code}",
            )
        )

    # 3. Rail well (15 x 25mm, depth=6.0mm, smooth rounded floor) + spherical finger scoop + label
    rail_w = rail_thickness * 3.0  # 15.0mm
    rail_depth = rail_thickness + 1.0  # 6.0mm
    rail_z = train_inner_h - rail_depth
    rail_x = 202.0
    rail_y = 8.0
    elems.append(
        CompartmentElement(
            shape=ElementShape.RECT,
            size=(rail_w, rail_length),
            offset=(rail_x, rail_y),
            depth=rail_depth,
            z_offset=rail_z,
            bottom_rounding=1.5,
            pull_out=False,
            label="RailWell",
        )
    )
    elems.append(
        finger_bite(
            (rail_x + rail_w / 2.0, rail_y + rail_length),
            diameter=12.0,
            depth=rail_depth,
            z_offset=rail_z,
            spherical=True,
            label="RailBite",
        )
    )
    elems.append(
        CompartmentElement(
            shape=ElementShape.TEXT,
            shape_file="Rails",
            size=(14.0, 4.5),
            offset=(rail_x + (rail_w - 14.0) / 2.0, 2.0),
            depth=label_depth,
            z_offset=deck_label_z,
            color="#ffffff",
            pull_out=False,
            label="RailsLabel",
        )
    )
    return tuple(elems)


def _large_tokens_elements() -> tuple[CompartmentElement, ...]:
    """LargeTokensBox: 48 smooth major-company token wells (12x4) with spherical scoops & logos."""
    elems: list[CompartmentElement] = []
    tok_d = token_diameter + 0.5  # 15.5mm
    tok_r = tok_d / 2.0
    bite_d = 12.0
    pitch = 17.8
    row_cys = (9.5, 30.0, 50.5, 71.0)
    label_depth = 0.4
    deck_label_z = large_inner_h - label_depth
    major_logos = (
        ("Oe", str(ASSETS / "major_oe.svg")),
        ("MS", str(ASSETS / "major_ms.svg")),
        ("CVC", str(ASSETS / "major_cvc.svg")),
        ("NPP", str(ASSETS / "major_npp.svg")),
        ("SdC", str(ASSETS / "major_sdc.svg")),
        ("TSS", str(ASSETS / "major_tss.svg")),
        ("StSp", str(ASSETS / "major_stsp.svg")),
        ("FEC", str(ASSETS / "major_fec.svg")),
    )
    for i in range(12):
        cx = 3.0 + tok_r + pitch * i
        for r_idx, cy in enumerate(row_cys):
            elems.append(
                CompartmentElement(
                    shape=ElementShape.CIRCLE,
                    size=(tok_d, tok_d),
                    offset=(cx - tok_r, cy - tok_r),
                    depth=large_inner_h,
                    bottom_rounding=1.5,
                    pull_out=False,
                    label=f"MajorToken_{r_idx}_{i}",
                )
            )
        # Smooth spherical scoops at outer edges & between middle rows
        for b_idx, by in enumerate((bite_d / 2.0, 40.25, 60.75, slip_large_inner_l - bite_d / 2.0)):
            elems.append(
                finger_bite(
                    (cx, by),
                    diameter=bite_d,
                    depth=large_inner_h,
                    z_offset=0.0,
                    spherical=True,
                    label=f"MajorBite_{b_idx}_{i}",
                )
            )
        if i < len(major_logos):
            code, svg_path = major_logos[i]
            lw, lh = 10.5, 4.4
            elems.append(
                CompartmentElement(
                    shape=ElementShape.SVG,
                    shape_file=svg_path,
                    size=(lw, lh),
                    offset=(cx - lw / 2.0, 19.75 - lh / 2.0),
                    depth=label_depth,
                    z_offset=deck_label_z,
                    color="#ffffff",
                    pull_out=False,
                    label=f"MajorLogo_{code}",
                )
            )
    return tuple(elems)


def _inside_token_tray_elements() -> tuple[CompartmentElement, ...]:
    """InsideTokenTray: 5-col smooth stepped token wells with spherical scoops & FC/+10 logos."""
    elems: list[CompartmentElement] = []
    tok_d = token_diameter + 0.5
    tok_r = tok_d / 2.0
    bite_d = 12.0
    pitch = token_diameter + 3.0
    row_cys = (9.5, 30.0, 50.5, 70.7)
    label_depth = 0.4
    deck_label_z = inside_inner_h - label_depth
    col_cxs: list[float] = []
    for i in range(5):
        cx = 4.0 + tok_r + pitch * i
        col_cxs.append(cx)
        outer_depth = 5.2 if i == 4 else 8.8
        outer_z = inside_inner_h - outer_depth
        # Outer rows 0 & 3 for all 5 columns
        for r_idx in (0, 3):
            elems.append(
                CompartmentElement(
                    shape=ElementShape.CIRCLE,
                    size=(tok_d, tok_d),
                    offset=(cx - tok_r, row_cys[r_idx] - tok_r),
                    depth=outer_depth,
                    z_offset=outer_z,
                    bottom_rounding=1.5,
                    pull_out=False,
                    label=f"InsideToken_{r_idx}_{i}",
                )
            )
        # Smooth spherical outer scoops
        for b_idx, by in enumerate((bite_d / 2.0, inside_inner_l - bite_d / 2.0)):
            elems.append(
                finger_bite(
                    (cx, by),
                    diameter=bite_d,
                    depth=outer_depth,
                    z_offset=outer_z,
                    spherical=True,
                    label=f"InsideOuterBite_{b_idx}_{i}",
                )
            )
        # Middle rows 1 & 2 for cols 0, 2, 3 (leaving cols 1 & 4 for FC and +10 logos)
        if i not in (1, 4):
            for r_idx in (1, 2):
                elems.append(
                    CompartmentElement(
                        shape=ElementShape.CIRCLE,
                        size=(tok_d, tok_d),
                        offset=(cx - tok_r, row_cys[r_idx] - tok_r),
                        depth=8.8,
                        z_offset=inside_inner_h - 8.8,
                        bottom_rounding=1.5,
                        pull_out=False,
                        label=f"InsideToken_{r_idx}_{i}",
                    )
                )
            for b_idx, by in enumerate((40.25, 60.6)):
                elems.append(
                    finger_bite(
                        (cx, by),
                        diameter=bite_d,
                        depth=8.8,
                        z_offset=inside_inner_h - 8.8,
                        spherical=True,
                        label=f"InsideMidBite_{b_idx}_{i}",
                    )
                )
    # Official FC and +10 logos in the two dedicated open deck columns (cols 1 and 4)
    for col_idx, code, svg_path in (
        (1, "FC", str(ASSETS / "company_fc.svg")),
        (4, "M10", str(ASSETS / "machine_10.svg")),
    ):
        lw, lh = 14.0, 7.0
        elems.append(
            CompartmentElement(
                shape=ElementShape.SVG,
                shape_file=svg_path,
                size=(lw, lh),
                offset=(col_cxs[col_idx] - lw / 2.0, 40.25 - lh / 2.0),
                depth=label_depth,
                z_offset=deck_label_z,
                color="#ffffff",
                pull_out=False,
                label=f"InsideLogo_{code}",
            )
        )
    # Far-end token well + smooth spherical scoop
    far_cx = inside_inner_w - tok_r - 12.0
    far_cy = 40.1
    elems.append(
        CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(tok_d, tok_d),
            offset=(far_cx - tok_r, far_cy - tok_r),
            depth=8.8,
            z_offset=inside_inner_h - 8.8,
            bottom_rounding=1.5,
            pull_out=False,
            label="InsideFarToken",
        )
    )
    elems.append(
        finger_bite(
            (far_cx + tok_r, far_cy),
            diameter=bite_d,
            depth=8.8,
            z_offset=inside_inner_h - 8.8,
            spherical=True,
            label="InsideFarBite",
        )
    )
    return tuple(elems)


# ── 2. Train & Wagon Cards Box (5 pockets: 3 trains + 2 wagons) ───
t_box = project.box(
    BoxType.SLIPOVER,
    "TrainBox",
    size=(tray_width, train_box_len, tray_height),
    lid=_lid(
        "Trains",
        "blue",
        logo=str(ASSETS / "train_icon.svg"),
        logo_size_mm=16.0,
    ),
    expandable=False,
)
for slot in range(5):
    is_train = slot < 3
    t_box.compartment(
        f"{'Train' if is_train else 'Wagon'}Slot_{slot + 1}",
        width_ratio=0.2,
        is_card=True,
        cut=FingerCut.THROUGH_FLOOR,
        elements=_train_slot_elements(slot),
        component="Train Cards" if is_train else "Wagon Cards",
        count=12 if is_train else 9,
    )

# ── 3. Corporate Shares Boxes (2 full-width boxes, 5 companies each)
# 8 major companies x 9 shares = 72, Ferrocarril Central = 10, Help/Commissioner = 12
_share_slot_allocs: tuple[tuple[tuple[str, int], ...], ...] = (
    (
        ("Corporate Share Cards", 9),
        ("Corporate Share Cards", 9),
        ("Corporate Share Cards", 9),
        ("Corporate Share Cards", 9),
        ("Corporate Share Cards", 9),
    ),
    (
        ("Corporate Share Cards", 9),
        ("Corporate Share Cards", 9),
        ("Corporate Share Cards", 9),
        ("Corporate Share Cards", 10),
        ("Help & Commissioner Cards", 12),
    ),
)
for i in range(2):
    s_box = project.box(
        BoxType.SLIPOVER,
        f"SharesBox_{i + 1}",
        size=(tray_width, train_box_len, tray_height),
        lid=_lid("Shares", "royalblue"),
        expandable=False,
    )
    for slot in range(5):
        comp_name, qty = _share_slot_allocs[i][slot]
        s_box.compartment(
            f"ShareSlot_{slot + 1}",
            width_ratio=0.2,
            is_card=True,
            cut=FingerCut.THROUGH_FLOOR,
            component=comp_name,
            count=qty,
        )

# ── 4. Machine / Minor Companies & Concession Box (LastBox) ───────
last_box = project.box(
    BoxType.SLIPOVER,
    "LastBox",
    size=(tray_width, train_box_len, tray_height),
    lid=_lid("Machine/Minor", "teal"),
)
last_box.compartment(
    "MinorAndRails",
    elements=_last_box_elements(),
    allocates={
        "Concession Cards": 6,
        "Minor Company Tokens": 30,
        "Rail Pieces": 3,
    },
)

# ── 5. Large Tokens Box & Nested Inside Token Tray (2-tier under 1 slipover lid) ─
large_tokens = project.box(
    BoxType.SLIPOVER,
    "LargeTokensBox",
    size=(tray_width, rest_section_len, usable_height),
    body_height=large_body_h,
    lid=_lid("Major Tokens", "darkblue"),
)
large_tokens.compartment(
    "MajorTokens",
    elements=_large_tokens_elements(),
    component="Major Company Tokens",
    count=48,
)

inside_tray = project.box(
    BoxType.NO_LID,
    "InsideTokenTray",
    size=(inside_tray_w, inside_tray_l, inside_tray_h),
    wall_thickness=inside_wall,
    nested_in="LargeTokensBox",
)
inside_tray.compartment(
    "InsideTokens",
    elements=_inside_token_tray_elements(),
    component="Ferrocarril Central & Yellow Tokens",
    count=17,
)

# ── Export ────────────────────────────────────────────────────────
if __name__ == "__main__":
    run(project)
