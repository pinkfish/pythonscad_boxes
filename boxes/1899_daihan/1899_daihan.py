#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""1899: Daihan board game organizer.

BoardGameGeek: https://boardgamegeek.com/boardgame/428264/1899-daihan
Rulebook: https://boardgamegeek.com/filepage/290153/1899-daihan-rulebook

Ports examples/1899daihan.scad to the pyboxbuilder Project API.
Organizes 144 track hex tiles (64 Yellow, 48 Green, 32 Brown), 72 corporate
share certificates, 276 paper banknotes, 56 corporation tokens across 8 Korean
Empire railroad companies (Daihan, Gyeongbu, Pyeongyang, Buha, Honam, Yeongnam,
Fives Lille, Russia), 28 train cards, 7 private companies, and 31 extra tokens.
"""

import math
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
    ScoopSide,
    run,
)

ASSETS = (
    Path(__file__).resolve().parent / "assets"
    if "__file__" in globals()
    else ROOT / "boxes" / "1899_daihan" / "assets"
)

# ── Box & Board Dimensions ────────────────────────────────────────
box_length = 305.0
box_width = 225.0
box_height = 63.0

board_thickness = 13.0
usable_height = box_height - board_thickness  # 50.0mm

wall_thickness = 3.0
floor_thickness = 2.0
lid_thickness = 2.0

# ── Components & Dimensions ───────────────────────────────────────
tile_width = 40.0
tile_radius = tile_width / 2.0 / math.cos(math.radians(30.0))
tile_thickness = 2.5

disc_diameter = 14.0
disc_thickness = 5.0

money_width = 44.0
money_length = 68.0

small_card_width = 48.0
small_card_length = 71.0

card_width = 66.0
card_length = 91.0
single_card_thickness = 0.6

# ── Box Sizing ────────────────────────────────────────────────────
hex_box_width = tile_radius * 6.0 + wall_thickness * 3.0   # ~147.5mm
hex_box_length = tile_width * 3.0 + wall_thickness * 3.0   # 129.0mm
hex_box_height = tile_thickness * 4.0 + floor_thickness + lid_thickness + 2.0  # 16.0mm

money_box_width = box_width - hex_box_width - 1.0          # ~76.5mm
money_box_length = hex_box_length * 2.0                    # 258.0mm
money_box_height = usable_height / 3.0                     # ~16.66mm

share_box_width = money_box_width
share_box_length = money_box_length
share_box_height = usable_height / 3.0

train_card_box_width = small_card_length + wall_thickness * 2.0   # 77.0mm
train_card_box_length = small_card_width + wall_thickness * 2.0   # 54.0mm
train_card_box_height = single_card_thickness * 48.0 + floor_thickness + lid_thickness  # 32.8mm

company_marker_box_width = hex_box_width
company_marker_box_length = disc_diameter * 2.0 + wall_thickness * 5.0  # 43.0mm
company_marker_box_height = usable_height - hex_box_height * 2.0        # 18.0mm

private_card_box_width = card_length + wall_thickness * 2.0            # 97.0mm
private_card_box_length = card_width + wall_thickness * 2.0            # 72.0mm
private_card_box_height = company_marker_box_height

extra_bits_box_width = hex_box_width - private_card_box_width           # ~50.5mm
extra_bits_box_length = private_card_box_length
extra_bits_box_height = company_marker_box_height

project = Project(
    "1899Daihan",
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

# ── Game Component Inventory (verified against 1899 DAIHAN Rulebook pp. 3-5, 19) ──
for _tile_name, _tile_qty in [
    ("Yellow Track Hex Tiles", 64),
    ("Green Track Hex Tiles", 48),
    ("Brown Track Hex Tiles", 32),
]:
    project.define_tile(_tile_name, _tile_qty, size=(tile_width, tile_width, tile_thickness), bulk=True)
project.define_cards(
    "Corporate Share Certificates",
    72,
    size=(small_card_width, small_card_length),
    thickness=single_card_thickness,
)
project.define_piece("Paper Banknotes", 276, size=(money_width, money_length), bulk=True)
project.define_piece("Corporation Tokens", 56, diameter=disc_diameter, thickness=disc_thickness, bulk=True)
project.define_cards("Private Company Cards", 7, size=(card_width, card_length), thickness=single_card_thickness)
project.define_piece("Product Hub Tokens", 12, bulk=True)
project.define_piece("Executive Car Tokens", 12, bulk=True)
project.define_piece("Product Source Tokens", 4, bulk=True)
project.define_piece("Priority Deal, Round & Gyeongin Markers", 3, bulk=True)
project.define_cards("Train Cards", 28, size=(small_card_width, small_card_length), thickness=single_card_thickness)
project.component("Game Board", 1, kind="board")
project.component("Revenue Board", 1, kind="board")
project.component("Corporation Charters", 8, kind="board")

project.board(
    "Game Board, Revenue Board & Charters",
    size=(box_width, box_length, board_thickness),
    position=(0.0, 0.0, usable_height),
    count=10,
    notes="Mounted map board, revenue board, and 8 corporation charters atop insert",
    allocates={"Game Board": 1, "Revenue Board": 1, "Corporation Charters": 8},
)

HEX_PATTERN = PatternBuilder(PatternType.TUMBLING_BLOCKS)
DAIHAN_FONT = "Georgia:style=Bold"


def _lid(
    text: str,
    frame_color: str | None = None,
    *,
    logo: str | None = None,
    logo_size_mm: float = 16.0,
) -> LidBuilder:
    return LidBuilder(
        text=text,
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.DOUBLE_FRAME,
        label_finial=LabelFinial.DIAMOND,
        font=DAIHAN_FONT,
        pattern=HEX_PATTERN,
        text_color=Color("white"),
        frame_color=Color(frame_color) if frame_color else None,
        logo=logo,
        logo_color=Color("white") if logo else None,
        logo_position="left",
        label_logo_size_mm=logo_size_mm if logo else None,
    )

# ── Interior Geometry Helpers (from 1899_daihan.scad) ─────────────
hex_inner_w = hex_box_width - wall_thickness * 2.0                 # ~141.564mm
hex_inner_l = hex_box_length - wall_thickness * 2.0                # 123.0mm
hex_inner_h = hex_box_height - floor_thickness - lid_thickness     # 12.0mm
company_inner_h = company_marker_box_height - floor_thickness - lid_thickness  # 14.0mm


def _hex_box_elements(
    cell_labels: dict[tuple[int, int], str] | None = None,
) -> tuple[CompartmentElement, ...]:
    """HexBox: 3x3 flat-top hex grid with central pillars, shared 18mm base holes, and optional labels."""
    elems: list[CompartmentElement] = []
    tw = 39.0  # 38.1mm 18xx hex tile + 0.9mm slip clearance
    p2p = tw / math.cos(math.radians(30.0))  # ~45.033mm
    col_gap = 2.4
    row_gap = 2.2
    x_margin = (hex_inner_w - 3.0 * p2p - 2.0 * col_gap) / 2.0
    y_margin = (hex_inner_l - 3.0 * tw - 2.0 * row_gap) / 2.0
    label_depth = 0.4
    for col in range(3):
        cx = x_margin + p2p / 2.0 + col * (p2p + col_gap)
        for row in range(3):
            cy = y_margin + tw / 2.0 + row * (tw + row_gap)
            elems.append(
                CompartmentElement(
                    shape=ElementShape.HEXAGON,
                    size=(tw, tw),
                    rotation=0.0,
                    offset=(cx - p2p / 2.0, cy - tw / 2.0),
                    depth=hex_inner_h,
                    pull_out=False,
                    push_block_height=1.2,
                    push_block_width=10.0,
                    label=f"Hex_{row}_{col}",
                )
            )
            if cell_labels and (row, col) in cell_labels:
                lbl = cell_labels[(row, col)]
                lbl_w = 12.0
                lbl_h = 4.5
                elems.append(
                    CompartmentElement(
                        shape=ElementShape.TEXT,
                        shape_file=lbl,
                        size=(lbl_w, lbl_h),
                        offset=(cx + 11.5 - lbl_w / 2.0, cy - lbl_h / 2.0),
                        depth=label_depth,
                        z_offset=0.0,
                        color="#ffffff",
                        pull_out=False,
                        label=f"HexLabel_{row}_{col}",
                    )
                )
        # Remove the flat wall between adjacent hexes in each column and place a
        # larger 18mm through-floor push-out hole in the base spanning both hexes.
        flat_edge = tw / math.sqrt(3.0)
        hole_d = 18.0
        for row in range(2):
            by = y_margin + (row + 1) * tw + (row + 0.5) * row_gap
            elems.append(
                CompartmentElement(
                    shape=ElementShape.RECT,
                    size=(flat_edge, row_gap + 0.4),
                    offset=(cx - flat_edge / 2.0, by - (row_gap + 0.4) / 2.0),
                    depth=hex_inner_h,
                    pull_out=False,
                    label=f"HexGap_{col}_{row}",
                )
            )
            elems.append(
                CompartmentElement(
                    shape=ElementShape.CIRCLE,
                    size=(hole_d, hole_d),
                    offset=(cx - hole_d / 2.0, by - hole_d / 2.0),
                    depth=hex_inner_h,
                    bottom_rounding=0.0,
                    pull_out=False,
                    push_hole_diameter=hole_d,
                    push_hole_offset=(0.0, 0.0),
                    label=f"HexPush_{col}_{row}",
                )
            )
    return tuple(elems)


company_inner_w = company_marker_box_width - wall_thickness * 2.0 - 2.4  # ~139.16mm
company_inner_l = company_marker_box_length - wall_thickness * 2.0 + 0.6  # 37.6mm
company_col_pitch = 16.8


# Official 8 major railroad corporations from 1899: Daihan rulebook (pp. 3-4)
_COMPANY_LOGOS: tuple[tuple[str, str], ...] = (
    ("Daihan", str(ASSETS / "company_daihan.svg")),
    ("Gyeongbu", str(ASSETS / "company_gyeongbu.svg")),
    ("Pyeongyang", str(ASSETS / "company_pyeongyang.svg")),
    ("Buha", str(ASSETS / "company_buha.svg")),
    ("Honam", str(ASSETS / "company_honam.svg")),
    ("Yeongnam", str(ASSETS / "company_yeongnam.svg")),
    ("FivesLille", str(ASSETS / "company_fives_lille.svg")),
    ("Russia", str(ASSETS / "company_russia.svg")),
)


def _company_marker_elements(
    companies: tuple[tuple[str, str], ...],
) -> tuple[CompartmentElement, ...]:
    """CompanyMarkerBox: 2x8 circular disc wells (d=14mm) with smooth scoops & company SVG logos.

    Each pair of columns holds one railroad company's 7 corporation tokens
    (2+2 in the first column, 2+1 in the second column). Flush white floor
    labels mark ``2x`` / ``1x`` disc counts per well and each company's official
    SVG emblem is inlaid along the center spine between the front and back rows.
    """
    elems: list[CompartmentElement] = []
    r = disc_diameter / 2.0  # 7.0mm
    pitch = company_col_pitch
    x0 = (company_inner_w - 7.0 * pitch) / 2.0
    deep_d = disc_thickness * 2.0 + 1.0    # 11.0mm (2-disc stack)
    shallow_d = disc_thickness + 1.0       # 6.0mm (1-disc stack on odd columns of row 1)
    cut_overshoot = 2.0
    label_depth = 0.4
    deck_label_z = company_inner_h - label_depth

    cy0 = 7.0   # Row 0 (front, tangent to y=0 interior wall)
    cy1 = 30.6  # Row 1 (back, tangent to y=37.6 interior wall)
    scoop_w = 12.0
    for i in range(8):
        cx = x0 + pitch * i
        z0 = company_inner_h - deep_d
        # Row 0 (front, 2-disc deep well + open rounded channel straight into front finger_hole)
        elems.append(
            CompartmentElement(
                shape=ElementShape.CIRCLE,
                size=(disc_diameter, disc_diameter),
                offset=(cx - r, cy0 - r),
                depth=deep_d + cut_overshoot,
                z_offset=z0,
                pull_out=False,
                label=f"CompanyDisc_0_{i}",
            )
        )
        elems.append(
            CompartmentElement(
                shape=ElementShape.ROUNDED_RECT,
                size=(scoop_w, r),
                offset=(cx - scoop_w / 2.0, 0.0),
                corner_radius=0.5,
                bottom_rounding=3.0,
                depth=deep_d + cut_overshoot,
                z_offset=z0,
                pull_out=False,
                label=f"CompanyBite_0_{i}",
            )
        )
        elems.append(
            CompartmentElement(
                shape=ElementShape.TEXT,
                shape_file="2x",
                size=(8.0, 5.5),
                offset=(cx - 4.0, cy0 - 2.75),
                depth=label_depth,
                z_offset=z0,
                color="#ffffff",
                pull_out=False,
                label=f"CompanyCount_0_{i}",
            )
        )

        # Row 1 (back, alternating 2-disc / 1-disc well + open rounded channel straight into back finger_hole)
        d1 = shallow_d if (i % 2 == 1) else deep_d
        z1 = company_inner_h - d1
        elems.append(
            CompartmentElement(
                shape=ElementShape.CIRCLE,
                size=(disc_diameter, disc_diameter),
                offset=(cx - r, cy1 - r),
                depth=d1 + cut_overshoot,
                z_offset=z1,
                pull_out=False,
                label=f"CompanyDisc_1_{i}",
            )
        )
        elems.append(
            CompartmentElement(
                shape=ElementShape.ROUNDED_RECT,
                size=(scoop_w, r),
                offset=(cx - scoop_w / 2.0, cy1),
                corner_radius=0.5,
                bottom_rounding=2.0 if (i % 2 == 1) else 3.0,
                depth=d1 + cut_overshoot,
                z_offset=z1,
                pull_out=False,
                label=f"CompanyBite_1_{i}",
            )
        )
        elems.append(
            CompartmentElement(
                shape=ElementShape.TEXT,
                shape_file="1x" if (i % 2 == 1) else "2x",
                size=(8.0, 5.5),
                offset=(cx - 4.0, cy1 - 2.75),
                depth=label_depth,
                z_offset=z1,
                color="#ffffff",
                pull_out=False,
                label=f"CompanyCount_1_{i}",
            )
        )

    # Official company SVG logos along the wide 8.6mm center spine
    spine_y = (cy0 + cy1) / 2.0
    logo_size = 7.6
    for grp, (comp_name, logo_path) in enumerate(companies):
        grp_cx = x0 + (grp * 2 + 0.5) * pitch
        elems.append(
            CompartmentElement(
                shape=ElementShape.SVG,
                shape_file=logo_path,
                size=(logo_size, logo_size),
                offset=(grp_cx - logo_size / 2.0, spine_y - logo_size / 2.0),
                depth=label_depth,
                z_offset=deck_label_z,
                color="#ffffff",
                pull_out=False,
                label=f"CompanyLogo_{comp_name}",
            )
        )
    return tuple(elems)


# ── 1. Hex Tile Boxes (144 official tiles: 64 Yellow, 48 Green, 32 Brown; 0 Grey) ──
# 4 trays × 9 wells = 36 wells (4 tiles/well):
#   HexBox_1: 9 Yellow (36) — single color, no floor labels needed
#   HexBox_2: 7 Yellow (28) + 2 Green (8) — mixed colors, labeled per well
#   HexBox_3: 9 Green (36) — single color, no floor labels needed
#   HexBox_4: 1 Green (4) + 8 Brown (32) — mixed colors, labeled per well
_hex2_labels: dict[tuple[int, int], str] = {
    (r, c): ("Green" if (c == 2 and r >= 1) else "Yellow")
    for c in range(3)
    for r in range(3)
}
_hex4_labels: dict[tuple[int, int], str] = {
    (r, c): ("Green" if (c == 0 and r == 0) else "Brown")
    for c in range(3)
    for r in range(3)
}
_hex_tile_tiers: list[tuple[str, dict[str, int], dict[tuple[int, int], str] | None]] = [
    ("Yellow Track", {"Yellow Track Hex Tiles": 36}, None),
    ("Yellow & Green", {"Yellow Track Hex Tiles": 28, "Green Track Hex Tiles": 8}, _hex2_labels),
    ("Green Track", {"Green Track Hex Tiles": 36}, None),
    ("Green & Brown", {"Green Track Hex Tiles": 4, "Brown Track Hex Tiles": 32}, _hex4_labels),
]
for box_num, (lid_label, tile_allocs, cell_labels) in enumerate(_hex_tile_tiers, start=1):
    box = project.box(
        BoxType.CAP,
        f"HexBox_{box_num}",
        size=(hex_box_width, hex_box_length, hex_box_height),
        lid=_lid(lid_label, "darkgreen"),
    )
    box.compartment(
        "Tiles",
        elements=_hex_box_elements(cell_labels=cell_labels),
        allocates=tile_allocs,
    )

# ── 2. Share & Money Boxes ────────────────────────────────────────
for i in range(2):
    s_box = project.box(
        BoxType.CAP,
        f"ShareBox_{i + 1}",
        size=(share_box_width, share_box_length, share_box_height),
        lid=_lid("Shares", "navy"),
    )
    for slot in range(4):
        s_box.compartment(
            f"Slot_{slot + 1}",
            length_ratio=0.25,
            is_card=True,
            cut=FingerCut.THROUGH_FLOOR,
            component="Corporate Share Certificates",
            count=9,
        )

m_box = project.box(
    BoxType.CAP,
    "MoneyBox",
    size=(money_box_width, money_box_length, money_box_height),
    lid=_lid(
        "Money",
        "gold",
        logo=str(ASSETS / "coin.svg"),
        logo_size_mm=16.0,
    ),
)
_money_counts = (60, 60, 56, 50, 50)  # 276 banknotes across 1, 5, 20, 100, 500
for slot, bill_qty in enumerate(_money_counts):
    m_box.compartment(
        f"Denom_{slot + 1}",
        length_ratio=0.2,
        is_card=True,
        cut=FingerCut.THROUGH_FLOOR,
        component="Paper Banknotes",
        count=bill_qty,
    )

# ── 3. Company Markers, Private Cards & Extra Bits ────────────────
_company_box_groups = [
    (_COMPANY_LOGOS[:4], "Daihan · GB · PY · BH"),
    (_COMPANY_LOGOS[4:], "Honam · YN · FL · RU"),
]
for i, (group_companies, lid_title) in enumerate(_company_box_groups):
    c_box = project.box(
        BoxType.SLIPOVER,
        f"CompanyMarkerBox_{i + 1}",
        size=(company_marker_box_width, company_marker_box_length, company_marker_box_height),
        lid=_lid(
            lid_title,
            logo=str(ASSETS / "locomotive.svg"),
            logo_size_mm=14.0,
        ),
    )
    c_box.compartment(
        "Tokens",
        elements=_company_marker_elements(group_companies),
        component="Corporation Tokens",
        count=28,
    )
    # Smooth rolled-mouth wall finger scoops aligned with every company column
    # so fingers reach straight in from the front/back edges to lift discs out.
    deep_d = disc_thickness * 2.0 + 1.0
    shallow_d = disc_thickness + 1.0
    for col in range(8):
        col_offset = (col - 3.5) * company_col_pitch
        c_box.finger_hole(
            ScoopSide.FRONT,
            width=12.0,
            depth=deep_d,
            offset=col_offset,
            mouth_flare=1.5,
        )
        c_box.finger_hole(
            ScoopSide.BACK,
            width=12.0,
            depth=shallow_d if (col % 2 == 1) else deep_d,
            offset=col_offset,
            mouth_flare=1.5,
        )

project.box(
    BoxType.SLIDING,
    "PrivateCompanyCards",
    size=(private_card_box_width, private_card_box_length, private_card_box_height),
    lid=_lid("Privates"),
    expandable=False,
).compartment(
    "Cards",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Private Company Cards",
    count=7,
)

project.box(
    BoxType.SLIPOVER,
    "ExtraBitsBox",
    size=(extra_bits_box_width, extra_bits_box_length, extra_bits_box_height),
    lid=_lid("Extra"),
).compartment(
    "Tokens",
    holds_pieces=True,
    rounded_corners=wall_thickness,
    allocates={
        "Product Hub Tokens": 12,
        "Executive Car Tokens": 12,
        "Product Source Tokens": 4,
        "Priority Deal, Round & Gyeongin Markers": 3,
    },
)

# ── 4. Train Card Box ─────────────────────────────────────────────
project.box(
    BoxType.SLIDING,
    "TrainCardBox",
    size=(train_card_box_width, train_card_box_length, min(train_card_box_height, usable_height)),
    lid=_lid(
        "Trains",
        "darkred",
        logo=str(ASSETS / "locomotive.svg"),
        logo_size_mm=14.0,
    ),
    expandable=False,
).compartment(
    "TrainCards",
    depth=min(train_card_box_height, usable_height) - floor_thickness - lid_thickness,
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Train Cards",
    count=28,
)

# ── Export ────────────────────────────────────────────────────────
if __name__ == "__main__":
    run(project)
