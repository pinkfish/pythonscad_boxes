#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""1835 board game organizer.

BoardGameGeek: https://boardgamegeek.com/boardgame/422/1835
Rulebook: https://boardgamegeek.com/filepage/30065/1835-rules-in-english
Ports examples/1835.scad to the pyboxbuilder Project API.
Organizes Prussian/Bavarian railroad company shares, money denominations,
hex track tiles, and the priority deal marker with automated spacers.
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
    finger_bite,
    run,
)

ASSETS = (
    Path(__file__).resolve().parent / "assets"
    if "__file__" in globals()
    else ROOT / "boxes" / "1835" / "assets"
)

# ── Box & Board Dimensions ────────────────────────────────────────
box_width = 216.0
box_length = 298.0
box_height = 50.0

board_thickness = 15.0
usable_height = box_height - board_thickness  # 35.0mm

wall_thickness = 2.0
floor_thickness = 2.0
lid_thickness = 2.0

share_width = 46.0
share_length = 66.0
money_length = 98.0
money_one_thickness = 5.0
large_marker_diameter = 20.0
tile_width = 40.0
tile_radius = tile_width / 2.0 / math.cos(math.radians(30.0))

# Row 1: MoneyBox_1, MoneyBox_2, MiddleBox (stacked to 35.0mm)
money_box_width = box_width - 1.0                                      # 215.0mm
money_box_length = money_length + wall_thickness * 2.0                 # 102.0mm
money_box_height_1 = floor_thickness + lid_thickness + money_one_thickness + 0.5  # 9.5mm
money_box_height_2 = money_box_height_1 - 1.0                          # 8.5mm
middle_box_height = usable_height - money_box_height_1 - money_box_height_2       # 17.0mm

# Row 2: 3x HexBox (stacked to 35.0mm: Yellow 13.0mm + Green 11.5mm + Brown 10.5mm)
hex_box_width = box_width - 1.0                                        # 215.0mm
hex_box_length = tile_radius * 6.0 + wall_thickness * 2.0              # ~142.564mm
hex_box_heights = (13.0, 11.5, 10.5)                                   # sum = 35.0mm

# Row 3: 4x SharesBox (stacked to 35.0mm) + FirstPlayerBox (24.0mm) + auto Spacer (11.0mm)
shares_box_width = share_length * 2.0 + 3.0 * 2.0                      # 138.0mm
shares_box_length = box_length - hex_box_length - money_box_length - 1.0  # ~52.436mm
shares_box_height = usable_height / 4.0                                # 8.75mm

first_player_box_width = box_width - shares_box_width - 1.0            # 77.0mm
first_player_box_length = shares_box_length                            # ~52.436mm
first_player_box_height = large_marker_diameter + 4.0                  # 24.0mm

project = Project(
    "EighteenThirtyFive",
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

# ── Game Component Inventory (with physical specs) ────────────────
project.define_piece("Banknotes", 200, bulk=True)
project.define_piece("Station Tokens", 41, diameter=6.0, thickness=3.0)
project.define_cards("Train Cards", 33, size=(share_width, share_length), thickness=0.35)
project.define_cards("Private Railroad Cards", 6, size=(share_width, share_length), thickness=0.35)
# Official 1835 Hans im Glück rulebook (p. 2): 147 yellow, green, and brown tiles (0 grey)
for _tile_name, _tile_qty in [
    ("Yellow Track Hex Tiles", 63),
    ("Green Track Hex Tiles", 53),
    ("Brown Track Hex Tiles", 31),
]:
    project.define_tile(_tile_name, _tile_qty, size=(tile_width, tile_width, 1.65), bulk=True)
project.define_cards("Company Share Certificates", 68, size=(share_width, share_length), thickness=0.35)
project.define_piece("First Player Marker", 1, size=(large_marker_diameter, 41.0, large_marker_diameter))
project.component("Game Board", 1, kind="board")
project.component("Share Price Index", 1, kind="board")
project.component("Company Charters", 8, kind="board")
project.component("Minor Company Charters", 6, kind="board")
project.component("Phase Reference Card", 1, kind="board")

project.board(
    "Game Board, Share Price Index & Charters",
    size=(box_width, box_length, board_thickness),
    position=(0.0, 0.0, usable_height),
    count=17,
    notes="Mounted map board, Share Price Index, 8 major charters, 6 minor charters, and phase card atop insert",
    allocates={
        "Game Board": 1,
        "Share Price Index": 1,
        "Company Charters": 8,
        "Minor Company Charters": 6,
        "Phase Reference Card": 1,
    },
)

TRAIN_PATTERN = PatternBuilder(PatternType.OCTAGON)
RAILWAY_FONT = "Georgia:style=Bold"


def _lid(
    text: str,
    frame_color: str,
    *,
    label_bg_color: str = "#1e242b",
    text_color: str = "#ffffff",
    logo: str | None = None,
    logo_color: str = "#f4c430",
    logo_position: str = "left",
    logo_size_mm: float = 16.0,
) -> LidBuilder:
    return LidBuilder(
        text=text,
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.DOUBLE_FRAME,
        label_finial=LabelFinial.SPEAR,
        font=RAILWAY_FONT,
        pattern=TRAIN_PATTERN,
        text_color=Color(text_color),
        frame_color=Color(frame_color),
        label_background_color=Color(label_bg_color),
        logo=logo,
        logo_color=Color(logo_color) if logo else None,
        logo_position=logo_position,
        label_logo_size_mm=logo_size_mm if logo else None,
    )


# ── 1. Bank Money Trays (2 stacked cap-lid trays, 4 denoms each)
for idx, (m_h, denom_label) in enumerate(
    [(money_box_height_1, "1-5-10-20"), (money_box_height_2, "50-100-200-500")],
    start=1,
):
    m_box = project.box(
        BoxType.SLIPOVER,
        f"MoneyBox_{idx}",
        size=(money_box_width, money_box_length, m_h),
        color=Color("#2d6a4f"),
        lid=_lid(
            f"Money {denom_label}",
            "#2d6a4f",
            label_bg_color="#1b4332",
            logo=str(ASSETS / "coin.svg"),
            logo_color="#f4c430",
            logo_position="left",
            logo_size_mm=16.0,
        ),
    )
    for slot in range(4):
        m_box.compartment(
            f"Denom_{slot + 1}",
            width_ratio=0.25,
            is_card=True,
            cut=FingerCut.THROUGH_FLOOR,
            component="Banknotes",
            count=25,
        )

# ── Interior Geometry Helpers (from 1835.scad) ────────────────────
middle_inner_h = middle_box_height - floor_thickness - lid_thickness  # 13.0mm
hex_inner_w = hex_box_width - wall_thickness * 2.0                    # 211.0mm
hex_inner_l = hex_box_length - wall_thickness * 2.0                   # ~138.564mm
first_player_inner_h = first_player_box_height - floor_thickness - lid_thickness  # 20.0mm


def _middle_box_elements() -> tuple[CompartmentElement, ...]:
    """MiddleBox: 40 circular token wells (14 rows), Trains well, stepped Private well."""
    elems: list[CompartmentElement] = []
    # 1. 14 columns of small circular token wells (d=6mm, depth=2.2mm for 2mm tokens)
    #    paired with wide spherical fingertip scoops (d=13mm, dipping 2.8mm — 0.6mm below
    #    the token seat so a fingertip slides underneath and rocks each token out easily)
    #    and official 1835 corporation logos / deck labels above each group.
    token_depths = (1, 1, 3, 3, 3, 3, 3, 3, 3, 4, 3, 3, 4, 4)
    tok_d = 6.0
    tok_r = tok_d / 2.0
    tok_depth = 2.2
    tok_z = middle_inner_h - tok_depth  # 10.8mm (0.2mm clearance above 2mm token)
    cut_overshoot = 2.0  # punch cleanly through the top surface (no coplanar skin)
    scoop_d = 13.0
    scoop_r = scoop_d / 2.0
    scoop_depth = 2.8
    scoop_z = middle_inner_h - scoop_depth  # 10.2mm (0.6mm below token floor for easy tilt-out)
    label_depth = 0.4
    deck_label_z = middle_inner_h - label_depth  # flush with top deck
    col_centers: list[float] = []
    for i, count in enumerate(token_depths):
        col_idx = i if i < 4 else i + 1
        cx = 5.0 + col_idx * 14.0 + tok_r
        col_centers.append(cx)
        for j in range(count):
            cy = 4.5 + j * 10.0
            elems.append(
                CompartmentElement(
                    shape=ElementShape.CIRCLE,
                    size=(tok_d, tok_d),
                    offset=(cx - tok_r, cy - tok_r),
                    depth=tok_depth + cut_overshoot,
                    z_offset=tok_z,
                    pull_out=False,
                    label=f"Token_{i}_{j}",
                )
            )
            scoop_cy = cy + 2.8
            elems.append(
                CompartmentElement(
                    shape=ElementShape.SPHERE_SCOOP,
                    size=(scoop_d, scoop_d),
                    offset=(cx - scoop_r, scoop_cy - scoop_r),
                    depth=scoop_depth,
                    z_offset=scoop_z,
                    pull_out=False,
                    label=f"TokenBite_{i}_{j}",
                )
            )

    # Flush white deck labels for utility & minor columns (0..3)
    lbl_cy = 46.5
    for i, tok_label in enumerate(("White", "Wheel", "1-3", "4-6")):
        cx = col_centers[i]
        lbl_w = 10.5 if len(tok_label) > 3 else 10.0
        lbl_h = 4.2
        elems.append(
            CompartmentElement(
                shape=ElementShape.TEXT,
                shape_file=tok_label,
                size=(lbl_w, lbl_h),
                offset=(cx - lbl_w / 2.0, lbl_cy - lbl_h / 2.0),
                depth=label_depth,
                z_offset=deck_label_z,
                color="#ffffff",
                pull_out=False,
                label=f"TokenLabel_{i}",
            )
        )

    # Official 1835 corporation 2-letter logos above each state railroad's token column(s)
    # Single-column corps: OL (4), BA (5), HE (6), WT (7), MS (8), SX (9)
    # Two-column corps: BY (10+11 = 6 tokens), PR (12+13 = 8 tokens)
    corp_token_logos: tuple[tuple[str, str, tuple[int, ...], float, float], ...] = (
        ("OL", str(ASSETS / "company_ol.svg"), (4,), 7.5, 4.4),
        ("BA", str(ASSETS / "company_ba.svg"), (5,), 7.5, 4.4),
        ("HE", str(ASSETS / "company_he.svg"), (6,), 7.5, 4.4),
        ("WT", str(ASSETS / "company_wt.svg"), (7,), 7.5, 4.4),
        ("MS", str(ASSETS / "company_ms.svg"), (8,), 7.5, 4.4),
        ("SX", str(ASSETS / "company_sx.svg"), (9,), 7.5, 4.4),
        ("BY", str(ASSETS / "company_by.svg"), (10, 11), 8.6, 5.0),
        ("PR", str(ASSETS / "company_pr.svg"), (12, 13), 8.6, 5.0),
    )
    for corp_code, logo_path, cols, logo_w, logo_h in corp_token_logos:
        grp_cx = sum(col_centers[c] for c in cols) / len(cols)
        elems.append(
            CompartmentElement(
                shape=ElementShape.SVG,
                shape_file=logo_path,
                size=(logo_w, logo_h),
                offset=(grp_cx - logo_w / 2.0, lbl_cy - logo_h / 2.0),
                depth=label_depth,
                z_offset=deck_label_z,
                color="#ffffff",
                pull_out=False,
                label=f"TokenLogo_{corp_code}",
            )
        )

    # 2. Trains card well (66.5 x 46.5mm, full depth) + left circular finger bite + floor label
    trains_w = share_length + 0.5  # 66.5mm
    trains_l = share_width + 0.5   # 46.5mm
    cards_y = 50.5
    elems.append(
        CompartmentElement(
            shape=ElementShape.RECT,
            size=(trains_w, trains_l),
            offset=(41.0, cards_y),
            depth=middle_inner_h + cut_overshoot,
            z_offset=0.0,
            pull_out=False,
            label="TrainsCards",
        )
    )
    elems.append(
        finger_bite(
            (41.0, cards_y + trains_l / 2.0),
            diameter=34.0,
            depth=middle_inner_h,
            z_offset=0.0,
            spherical=True,
            label="TrainsBite",
        )
    )
    elems.append(
        CompartmentElement(
            shape=ElementShape.TEXT,
            shape_file="Trains",
            size=(46.0, 14.0),
            offset=(41.0 + (trains_w - 46.0) / 2.0, cards_y + (trains_l - 14.0) / 2.0),
            depth=label_depth,
            z_offset=0.0,
            color="#ffffff",
            pull_out=False,
            label="TrainsLabel",
        )
    )

    # 3. Private company cards well (66 x 46mm, shallow stepped depth=4.5mm) + right bite + floor label
    priv_depth = 4.5
    priv_z = middle_inner_h - priv_depth  # 8.5mm
    elems.append(
        CompartmentElement(
            shape=ElementShape.RECT,
            size=(share_length, share_width),
            offset=(124.0, cards_y),
            depth=priv_depth + cut_overshoot,
            z_offset=priv_z,
            pull_out=False,
            label="PrivateCards",
        )
    )
    elems.append(
        finger_bite(
            (124.0 + share_length, cards_y + share_width / 2.0),
            diameter=28.0,
            depth=priv_depth,
            z_offset=priv_z,
            spherical=True,
            label="PrivateBite",
        )
    )
    elems.append(
        CompartmentElement(
            shape=ElementShape.TEXT,
            shape_file="Private",
            size=(46.0, 14.0),
            offset=(124.0 + (share_length - 46.0) / 2.0, cards_y + (share_width - 14.0) / 2.0),
            depth=label_depth,
            z_offset=priv_z,
            color="#ffffff",
            pull_out=False,
            label="PrivateLabel",
        )
    )
    return tuple(elems)


def _hex_box_elements(
    inner_h: float,
    col_labels: tuple[str, str, str, str, str] | None = None,
) -> tuple[CompartmentElement, ...]:
    """HexBox: 3x5 pointy-top hex grid with central push pillars, shared 18mm base holes, and floor labels."""
    elems: list[CompartmentElement] = []
    tw = 39.0  # 38.1mm 18xx hex tile + 0.9mm slip clearance
    p2p = tw / math.cos(math.radians(30.0))  # ~45.033mm
    col_gap = 2.6
    row_gap = 1.4
    x_margin = (hex_inner_w - 5.0 * tw - 4.0 * col_gap) / 2.0
    y_margin = (hex_inner_l - 3.0 * p2p - 2.0 * row_gap) / 2.0
    cut_overshoot = 2.0
    label_depth = 0.4
    for row in range(3):
        cy = y_margin + p2p / 2.0 + row * (p2p + row_gap)
        for col in range(5):
            cx = x_margin + tw / 2.0 + col * (tw + col_gap)
            elems.append(
                CompartmentElement(
                    shape=ElementShape.HEXAGON,
                    size=(tw, tw),
                    rotation=30.0,
                    offset=(cx - tw / 2.0, cy - p2p / 2.0),
                    depth=inner_h + cut_overshoot,
                    z_offset=0.0,
                    pull_out=False,
                    push_block_height=1.0,
                    push_block_width=10.0,
                    label=f"Hex_{row}_{col}",
                )
            )
            if col_labels is not None:
                lbl = col_labels[col]
                lbl_w = 18.0
                lbl_h = 5.5
                elems.append(
                    CompartmentElement(
                        shape=ElementShape.TEXT,
                        shape_file=lbl,
                        size=(lbl_w, lbl_h),
                        offset=(cx - lbl_w / 2.0, cy + 11.5 - lbl_h / 2.0),
                        depth=label_depth,
                        z_offset=0.0,
                        color="#ffffff",
                        pull_out=False,
                        label=f"HexLabel_{row}_{col}",
                    )
                )
        # Remove the flat wall between adjacent hexes in each row and place a
        # larger 18mm through-floor push-out hole in the base spanning both hexes.
        flat_edge = tw / math.sqrt(3.0)
        hole_d = 18.0
        for col in range(4):
            bx = x_margin + (col + 1) * tw + (col + 0.5) * col_gap
            elems.append(
                CompartmentElement(
                    shape=ElementShape.RECT,
                    size=(col_gap + 0.4, flat_edge),
                    offset=(bx - (col_gap + 0.4) / 2.0, cy - flat_edge / 2.0),
                    depth=inner_h + cut_overshoot,
                    z_offset=0.0,
                    pull_out=False,
                    label=f"HexGap_{row}_{col}",
                )
            )
            elems.append(
                CompartmentElement(
                    shape=ElementShape.CIRCLE,
                    size=(hole_d, hole_d),
                    offset=(bx - hole_d / 2.0, cy - hole_d / 2.0),
                    depth=inner_h + cut_overshoot,
                    z_offset=0.0,
                    bottom_rounding=0.0,
                    pull_out=False,
                    push_hole_diameter=hole_d,
                    push_hole_offset=(0.0, 0.0),
                    label=f"HexPush_{row}_{col}",
                )
            )
    return tuple(elems)


def _first_player_elements() -> tuple[CompartmentElement, ...]:
    """FirstPlayerBox: horizontal cylindrical marker cradle (d=20, l=41) + twin pinch bites."""
    # Fits comfortably inside slipover interior (~67.6 x 43.0mm for wall_thickness=3.0)
    cx, cy = 33.5, 21.25
    cradle_w, cradle_l = 20.5, 41.0
    bite_d = 20.0
    return (
        CompartmentElement(
            shape=ElementShape.ROUNDED_RECT,
            size=(cradle_w, cradle_l),
            offset=(cx - cradle_w / 2.0, cy - cradle_l / 2.0),
            corner_radius=2.0,
            bottom_rounding=9.5,
            depth=first_player_inner_h,
            pull_out=False,
            label="MarkerCradle",
        ),
        CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(bite_d, bite_d),
            offset=(cx - 12.0 - bite_d / 2.0, cy - bite_d / 2.0),
            bottom_rounding=8.0,
            depth=first_player_inner_h,
            pull_out=False,
            label="PinchBiteLeft",
        ),
        CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(bite_d, bite_d),
            offset=(cx + 12.0 - bite_d / 2.0, cy - bite_d / 2.0),
            bottom_rounding=8.0,
            depth=first_player_inner_h,
            pull_out=False,
            label="PinchBiteRight",
        ),
    )


# ── 2. Middle Box (Tokens, Trains & Private Companies) ────────────
middle_box = project.box(
    BoxType.CAP,
    "MiddleBox",
    size=(money_box_width, money_box_length, middle_box_height),
    color=Color("#334155"),
    lid=_lid(
        "Tokens/Trains",
        "#334155",
        label_bg_color="#1e293b",
        logo=str(ASSETS / "locomotive.svg"),
        logo_color="#f59e0b",
        logo_position="left",
        logo_size_mm=16.0,
    ),
)
middle_box.compartment(
    "TokensAndCards",
    elements=_middle_box_elements(),
    allocates={
        "Station Tokens": 41,
        "Train Cards": 33,
        "Private Railroad Cards": 6,
    },
)

# ── 3. Track Hex Tile Boxes (3 deeper tiers stacked to 35.0mm, inset lid) ──
# Yellow (53 tiles) gets its own deepest tray, Green (46 tiles) gets its own tray,
# and Brown (34 tiles) + Grey (4 tiles) share the 3rd tray with dedicated labeled spots
# (12 Brown wells in cols 0..3 + 3 Grey wells in col 4).
hex_tiers: list[
    tuple[str, float, str, str, str, str, dict[str, int], tuple[str, str, str, str, str] | None]
] = [
    (
        "Yellow Track",
        hex_box_heights[0],
        "#d4a017",
        "#b45309",
        "#1f2937",
        "#facc15",
        {"Yellow Track Hex Tiles": 63},
        None,
    ),
    (
        "Green Track",
        hex_box_heights[1],
        "#2e7d32",
        "#15803d",
        "#143322",
        "#4ade80",
        {"Green Track Hex Tiles": 53},
        None,
    ),
    (
        "Brown Track",
        hex_box_heights[2],
        "#8d5524",
        "#78350f",
        "#2c1810",
        "#f59e0b",
        {"Brown Track Hex Tiles": 31},
        None,
    ),
]
for tier, (tier_label, tier_h, box_col, frame_col, bg_col, icon_col, tier_allocs, col_labels) in enumerate(hex_tiers):
    tier_inner_h = tier_h - floor_thickness - lid_thickness
    h_box = project.box(
        BoxType.INSET,
        f"HexBox_{tier + 1}",
        size=(hex_box_width, hex_box_length, tier_h),
        color=Color(box_col),
        lid=_lid(
            tier_label,
            frame_col,
            label_bg_color=bg_col,
            logo=str(ASSETS / "track_hex.svg"),
            logo_color=icon_col,
            logo_position="left",
            logo_size_mm=16.0,
        ),
    )
    h_box.compartment(
        "HexGrid",
        elements=_hex_box_elements(tier_inner_h, col_labels=col_labels),
        allocates=tier_allocs,
    )

# ── 4. Railroad Company Shares (4 tiers stacked, slipover lid) ────
# Exact 8 German state railroad companies paired across the 4 share trays (68 certs total)
_share_trays = (
    ("BY · SX", "shares_by_sx.svg", ("BY_Bayern", 9), ("SX_Sachsen", 9)),
    ("BA · WT", "shares_ba_wt.svg", ("BA_Baden", 9), ("WT_Wuerttemberg", 9)),
    ("HE · PR", "shares_he_pr.svg", ("HE_Hessen", 8), ("PR_Preussen", 12)),
    ("MS · OL", "shares_ms_ol.svg", ("MS_Mecklenburg", 6), ("OL_Oldenburg", 6)),
)
for tier, (pair_label, icon_file, (comp_1, count_1), (comp_2, count_2)) in enumerate(_share_trays):
    s_box = project.box(
        BoxType.SLIPOVER,
        f"SharesBox_{tier + 1}",
        size=(shares_box_width, shares_box_length, shares_box_height),
        wall_thickness=1.5,
        color=Color("#8b1e1e"),
        lid=_lid(
            pair_label,
            "#8b1e1e",
            label_bg_color="#4a1010",
            logo=str(ASSETS / icon_file),
            logo_color="#f4c430",
            logo_position="left",
            logo_size_mm=15.0,
        ),
    )
    s_box.compartment(
        comp_1,
        width_ratio=0.5,
        is_card=True,
        cut=FingerCut.THROUGH_FLOOR,
        component="Company Share Certificates",
        count=count_1,
    )
    s_box.compartment(
        comp_2,
        width_ratio=0.5,
        is_card=True,
        cut=FingerCut.THROUGH_FLOOR,
        component="Company Share Certificates",
        count=count_2,
    )

# ── 5. First Player Marker Box (slipover lid, 24mm; auto spacer on top)
p_box = project.box(
    BoxType.SLIPOVER,
    "FirstPlayerBox",
    size=(first_player_box_width, first_player_box_length, first_player_box_height),
    wall_thickness=3.0,
    color=Color("#1e3a8a"),
    lid=_lid("First", "#1e3a8a", label_bg_color="#0f172a"),
)
p_box.compartment(
    "FirstPlayerMarker",
    elements=_first_player_elements(),
    component="First Player Marker",
    count=1,
)

project.stack_order("HexBox_1", "HexBox_2", "HexBox_3")

# ── Export ────────────────────────────────────────────────────────
if __name__ == "__main__":
    run(project)
