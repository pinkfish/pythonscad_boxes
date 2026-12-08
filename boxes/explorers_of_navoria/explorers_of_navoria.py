#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Explorers of Navoria board game organizer.

BoardGameGeek: https://boardgamegeek.com/boardgame/371932/explorers-of-navoria
Ports boxes/explorers_of_navoria/explorers_of_navoria.scad (and
lib/explorers_of_navoria_shared.scad) to the pyboxbuilder Project API.
Organizes 8 sliding player boxes (4 PlayerBox_*_One holding 9 trading posts +
crown + turn-order bird, and 4 PlayerBox_*_Two holding 4 favour markers + 3
explorers, all sunken 5mm into a full-tray grab terrace), favour tiles box,
3 sliding resource boxes (Swords, Apples, Crystals), adventure card box, and
open drawing-bag tray.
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
    run,
)

ASSETS = (
    Path(__file__).resolve().parent / "assets"
    if "__file__" in globals()
    else ROOT / "boxes" / "explorers_of_navoria" / "assets"
)

# ── Box & Board Dimensions (from explorers_of_navoria_shared.scad) ─
box_width = 211.0
box_length = 268.0
box_height = 68.0

board_thickness = 12.0
usable_height = box_height - board_thickness  # 56.0mm

wall_thickness = 3.0
floor_thickness = 2.0
lid_thickness = 2.0

# ── Component Dimensions ──────────────────────────────────────────
card_width = 68.0
card_length = 92.0
player_layout_thickness = 2.0
player_layout_num = 4
player_layout_width = 147.0
player_layout_length = 266.0
num_favour_tiles = 10

favour_tile_width = 72.0
favour_tile_length = 60.5
favour_tile_top_dip = 8.5

king_marker = 20.5
bird_length = 25.0
bird_diameter = 21.5
favour_marker_width = 23.5
favour_marker_length = 26.5
explorer_marker_height = 21.5
explorer_hat_width = 18.5
marker_thickness = 10.0

# ── Sub-Box Dimensions (exact explorers_of_navoria.scad formulas) ─
player_box_width = box_width - player_layout_width - 2.0  # 62.0mm
player_box_length = (box_length - 2.0) / 2.0  # 133.0mm
player_box_height = usable_height / 4.0  # 14.0mm

favour_box_width = box_width - player_box_width - 1.5  # 147.5mm
favour_box_length = favour_tile_width + wall_thickness * 2.0  # 78.0mm
favour_box_height = (
    lid_thickness * 2.0 + player_layout_thickness * num_favour_tiles / 2.0 + 0.5
)  # 14.5mm

stuff_box_width = favour_box_width / 3.0  # 49.167mm
stuff_box_length = favour_box_length  # 78.0mm
stuff_box_height = (
    usable_height - favour_box_height - 1.0 - player_layout_thickness * player_layout_num
)  # 32.5mm

card_box_width = box_width - player_box_width - 2.0  # 147.0mm
card_box_length = card_width + wall_thickness * 2.0 + 0.5  # 74.5mm
card_box_height = (
    usable_height - player_layout_thickness - 1.0 - player_layout_thickness * player_layout_num
)  # 45.0mm

bag_box_width = box_width - player_box_width - 2.0  # 147.0mm
bag_box_length = box_length - stuff_box_length - 2.0 - card_box_length  # 113.5mm
bag_box_height = card_box_height  # 45.0mm

project = Project(
    "ExplorersOfNavoria",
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
project.define_piece(
    "Trading Post Tokens",
    36,
    size=(17.5, 16.0, marker_thickness),
    svg=ASSETS / "trading_post_green.svg",
)
project.define_piece(
    "Favor Markers",
    16,
    size=(favour_marker_width, favour_marker_length, marker_thickness),
    svg=ASSETS / "favour_marker.svg",
)
project.define_piece(
    "Exploration Markers",
    12,
    size=(explorer_hat_width, explorer_marker_height, marker_thickness),
    svg=ASSETS / "explorer_green.svg",
)
project.define_piece(
    "Turn-Order Markers",
    4,
    size=(bird_length, bird_diameter, marker_thickness),
    svg=ASSETS / "bird_turn_order.svg",
)
project.define_piece(
    "Crown Markers",
    4,
    size=(king_marker, king_marker, marker_thickness),
)
project.define_tile(
    "Favour Tiles",
    num_favour_tiles,
    size=(favour_tile_width, favour_tile_length),
    svg=ASSETS / "favour_tile.svg",
)
for _goods_name in ("Sword Goods Tokens", "Apple Goods Tokens", "Crystal Goods Tokens"):
    project.define_piece(_goods_name, 18, bulk=True)
project.define_cards("Adventure Cards", 60, size=(card_width, card_length))
project.define_cards("Player Reference Cards", 4, size=(card_width, card_length))
project.define_piece("Action Tokens", 15, bulk=True)
project.define_piece("Cloth Draw Bag", 1, bulk=True)
project.component("Player Boards", 4, kind="board")
project.component("Main Board", 1, kind="board")
project.component("Rulebook", 1, kind="board")

project.board(
    "Player Boards",
    size=(player_layout_width, player_layout_length, player_layout_thickness * player_layout_num),
    position=(player_box_width, 0.0, usable_height - player_layout_thickness * player_layout_num),
    count=player_layout_num,
    component="Player Boards",
    notes="4 player layout boards resting atop the right column",
)
project.board(
    "Main Board & Rulebook",
    size=(box_width, box_length, board_thickness),
    position=(0.0, 0.0, usable_height),
    count=2,
    notes="Folded main board and rulebook on top",
    allocates={"Main Board": 1, "Rulebook": 1},
)

NAVORIA_PATTERN = PatternBuilder(PatternType.RING)
NAVORIA_FONT = "Georgia:style=Bold"

# ── Interior Geometry Helpers (from explorers_of_navoria_shared.scad)
player_inner_w = player_box_width - wall_thickness * 2.0   # 56.0mm
player_inner_l = player_box_length - wall_thickness * 2.0  # 127.0mm
player_inner_h = player_box_height - floor_thickness - lid_thickness  # 10.0mm

favour_inner_w = favour_box_width - wall_thickness * 2.0   # 141.5mm
favour_inner_l = favour_box_length - wall_thickness * 2.0  # 72.0mm
favour_inner_h = favour_box_height - floor_thickness - lid_thickness  # 10.5mm


def _player_one_elements(faction_key: str) -> tuple[CompartmentElement, ...]:
    """PlayerBoxOneBase: 5mm sunken grab terrace + King + Turn-Order Bird + all 9 Trading Posts."""
    svg_path = str(ASSETS / f"trading_post_{faction_key}.svg")
    post_w = 17.5 if faction_key in ("yellow", "purple") else 17.0
    post_h = 16.0
    bite_depth = 7.5
    elems: list[CompartmentElement] = [
        # Sunken 5mm upper grab terrace across entire tray so pieces protrude halfway for easy pickup
        CompartmentElement(
            shape=ElementShape.ROUNDED_RECT,
            size=(player_inner_w, player_inner_l),
            offset=(0.0, 0.0),
            corner_radius=wall_thickness,
            depth=5.0,
            pull_out=False,
            label="GrabTerrace",
        ),
    ]

    # 1. King / Crown marker (20.5 x 20.5mm) + left/right spherical finger bites
    king_x = (player_inner_w - king_marker) / 2.0  # 17.75mm
    king_cy = king_marker / 2.0  # 10.25mm
    elems.append(
        CompartmentElement(
            shape=ElementShape.ROUNDED_RECT,
            size=(king_marker, king_marker),
            offset=(king_x, 0.0),
            corner_radius=1.0,
            depth=player_inner_h,
            pull_out=False,
            label="CrownMarker",
        )
    )
    for b_idx, bx in enumerate((king_x, king_x + king_marker), start=1):
        elems.append(
            CompartmentElement(
                shape=ElementShape.CIRCLE,
                size=(16.0, 16.0),
                offset=(bx - 8.0, king_cy - 8.0),
                depth=bite_depth,
                pull_out=False,
                label=f"CrownBite_{b_idx}",
            )
        )

    # 2. Turn-Order Bird marker (25.0 x 21.5mm) + left/right spherical finger bites
    bird_x = (player_inner_w - bird_length) / 2.0  # 15.5mm
    bird_y = king_marker + 1.5  # 22.0mm
    bird_cy = bird_y + bird_diameter / 2.0  # 32.75mm
    elems.append(
        CompartmentElement(
            shape=ElementShape.SVG,
            shape_file=str(ASSETS / "bird_turn_order.svg"),
            size=(bird_length, bird_diameter),
            offset=(bird_x, bird_y),
            depth=player_inner_h,
            pull_out=False,
            label="BirdTurnOrder",
        )
    )
    for b_idx, bx in enumerate((bird_x, bird_x + bird_length), start=1):
        elems.append(
            CompartmentElement(
                shape=ElementShape.CIRCLE,
                size=(16.0, 16.0),
                offset=(bx - 8.0, bird_cy - 8.0),
                depth=bite_depth,
                pull_out=False,
                label=f"BirdBite_{b_idx}",
            )
        )

    # 3. 8 Trading Posts in 4 rows x 2 opposing columns (rotated ±90 deg -> 16.0 x post_w)
    #    + shared central 20mm spherical finger bites between each row pair
    rot_left = 90.0 if faction_key == "green" else -90.0
    rot_right = -rot_left
    for row in range(4):
        cy = 44.0 + row * 17.75 + post_w / 2.0  # 52.75 .. 106.0mm
        for col, (cx, rot) in enumerate(((10.0, rot_left), (46.0, rot_right))):
            elems.append(
                CompartmentElement(
                    shape=ElementShape.SVG,
                    shape_file=svg_path,
                    size=(post_w, post_h),
                    rotation=rot,
                    offset=(cx - post_h / 2.0, cy - post_w / 2.0),
                    depth=player_inner_h,
                    pull_out=False,
                    label=f"TradingPost_{row}_{col}",
                )
            )
        elems.append(
            CompartmentElement(
                shape=ElementShape.CIRCLE,
                size=(20.0, 20.0),
                offset=(player_inner_w / 2.0 - 10.0, cy - 10.0),
                depth=bite_depth,
                pull_out=False,
                label=f"PostBite_{row}",
            )
        )

    # 4. 9th Trading Post centered horizontally at the back + front spherical finger bite
    p9_cx = player_inner_w / 2.0  # 28.0mm
    p9_y = player_inner_l - post_h - 0.5  # 110.5mm
    elems.append(
        CompartmentElement(
            shape=ElementShape.SVG,
            shape_file=svg_path,
            size=(post_w, post_h),
            rotation=0.0,
            offset=(p9_cx - post_w / 2.0, p9_y),
            depth=player_inner_h,
            pull_out=False,
            label="TradingPost_9",
        )
    )
    elems.append(
        CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(18.0, 18.0),
            offset=(p9_cx - 9.0, p9_y - 9.0),
            depth=bite_depth,
            pull_out=False,
            label="PostBite_9",
        )
    )
    return tuple(elems)


def _player_two_elements(faction_key: str) -> tuple[CompartmentElement, ...]:
    """PlayerBoxTwoBase: 5mm sunken grab terrace + 4 Favour Markers + 3 Explorer Markers."""
    exp_svg = str(ASSETS / f"explorer_{faction_key}.svg")
    fav_svg = str(ASSETS / "favour_marker.svg")
    bite_depth = 7.5
    elems: list[CompartmentElement] = [
        # Sunken 5mm upper grab terrace across entire tray
        CompartmentElement(
            shape=ElementShape.ROUNDED_RECT,
            size=(player_inner_w, player_inner_l),
            offset=(0.0, 0.0),
            corner_radius=wall_thickness,
            depth=5.0,
            pull_out=False,
            label="GrabTerrace",
        ),
    ]

    # 1. 4 Favour Markers (23.5 x 26.5mm) in a 2x2 grid at the front + spherical finger bites
    fav_cxs = (15.25, 40.75)
    fav_cys = (15.0, 48.0)
    for r_idx, cy in enumerate(fav_cys):
        for c_idx, cx in enumerate(fav_cxs):
            elems.append(
                CompartmentElement(
                    shape=ElementShape.SVG,
                    shape_file=fav_svg,
                    size=(favour_marker_width, favour_marker_length),
                    rotation=180.0,
                    offset=(cx - favour_marker_width / 2.0, cy - favour_marker_length / 2.0),
                    depth=player_inner_h,
                    pull_out=False,
                    label=f"FavourMarker_{r_idx}_{c_idx}",
                )
            )
            for b_idx, dy in enumerate((-favour_marker_length / 2.0 + 2.0, favour_marker_length / 2.0), start=1):
                by = max(9.0, min(player_inner_l - 9.0, cy + dy))
                elems.append(
                    CompartmentElement(
                        shape=ElementShape.CIRCLE,
                        size=(18.0, 18.0),
                        offset=(cx - 9.0, by - 9.0),
                        depth=bite_depth,
                        pull_out=False,
                        label=f"FavourBite_{r_idx}_{c_idx}_{b_idx}",
                    )
                )

    # 2. 3 Explorer Markers (rotated 90 deg -> 21.5 x 18.5mm) in a centered column + left/right bites
    exp_cx = player_inner_w / 2.0  # 28.0mm
    for idx, cy in enumerate((74.0, 95.0, 116.0)):
        elems.append(
            CompartmentElement(
                shape=ElementShape.SVG,
                shape_file=exp_svg,
                size=(explorer_hat_width, explorer_marker_height),
                rotation=90.0,
                offset=(exp_cx - explorer_marker_height / 2.0, cy - explorer_hat_width / 2.0),
                depth=player_inner_h,
                pull_out=False,
                label=f"Explorer_{idx + 1}",
            )
        )
        for b_idx, dx in enumerate((-explorer_marker_height / 2.0, explorer_marker_height / 2.0), start=1):
            elems.append(
                CompartmentElement(
                    shape=ElementShape.CIRCLE,
                    size=(18.0, 18.0),
                    offset=(exp_cx + dx - 9.0, cy - 9.0),
                    depth=bite_depth,
                    pull_out=False,
                    label=f"ExplorerBite_{idx + 1}_{b_idx}",
                )
            )
    return tuple(elems)


def _favour_elements() -> tuple[CompartmentElement, ...]:
    """2 notched FavourTile silhouette wells (72.0 x 60.5mm, rotated 270/90 deg) + spherical bites."""
    svg_path = str(ASSETS / "favour_tile.svg")
    bite_d = 22.0  # r = 11.0mm in explorers_of_navoria.scad
    return (
        # Left favour tile (rotated 270 deg -> footprint 60.5 x 72.0)
        CompartmentElement(
            shape=ElementShape.SVG,
            shape_file=svg_path,
            size=(favour_tile_width, favour_tile_length),
            rotation=270.0,
            offset=(0.0, 0.0),
            depth=favour_inner_h,
            pull_out=False,
            label="FavourTileLeft",
        ),
        CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(bite_d, bite_d),
            offset=(favour_tile_length - favour_tile_top_dip - bite_d / 2.0, favour_tile_width / 2.0 - bite_d / 2.0),
            depth=favour_inner_h,
            pull_out=False,
            label="FavourBiteLeft",
        ),
        # Right favour tile (rotated 90 deg -> footprint 60.5 x 72.0)
        CompartmentElement(
            shape=ElementShape.SVG,
            shape_file=svg_path,
            size=(favour_tile_width, favour_tile_length),
            rotation=90.0,
            offset=(favour_inner_w - favour_tile_length, 0.0),
            depth=favour_inner_h,
            pull_out=False,
            label="FavourTileRight",
        ),
        CompartmentElement(
            shape=ElementShape.CIRCLE,
            size=(bite_d, bite_d),
            offset=(
                favour_inner_w - favour_tile_length + favour_tile_top_dip - bite_d / 2.0,
                favour_tile_width / 2.0 - bite_d / 2.0,
            ),
            depth=favour_inner_h,
            pull_out=False,
            label="FavourBiteRight",
        ),
    )


# ── Column 0: 8 Sliding Player Boxes (X = 0 .. 62) ────────────────
player_factions = [
    ("Green", "forestgreen"),
    ("Yellow", "gold"),
    ("Purple", "purple"),
    ("Black", "black"),
]

for layer_idx, (faction, color_name) in enumerate(player_factions):
    faction_key = faction.lower()
    player_ink = Color("black" if color_name == "gold" else "white")
    # Front stack: PlayerBox*One (9 Trading Posts + Crown + Turn-Order Bird)
    project.box(
        BoxType.SLIDING,
        f"PlayerBox_{faction}_One",
        size=(player_box_width, player_box_length, player_box_height),
        position=(0.0, 0.0, player_box_height * layer_idx),
        lid=LidBuilder(
            text="Player",
            label_mode=LabelMode.FRAMED,
            label_shape=LabelShape.SCROLL,
            label_finial=LabelFinial.SCROLLWORK,
            font=NAVORIA_FONT,
            pattern=NAVORIA_PATTERN,
            text_color=player_ink,
            frame_color=Color(color_name),
            logo=str(ASSETS / f"trading_post_{faction_key}.svg"),
            logo_color=player_ink,
            logo_position="left",
            label_logo_size_mm=14.0,
        ),
    ).compartment(
        "TradingPosts",
        size=(player_inner_w, player_inner_l),
        position=(0.0, 0.0),
        elements=_player_one_elements(faction_key),
        allocates={"Trading Post Tokens": 9, "Turn-Order Markers": 1, "Crown Markers": 1},
    )

    # Back stack: PlayerBox*Two (4 Favour Markers + 3 Explorers)
    project.box(
        BoxType.SLIDING,
        f"PlayerBox_{faction}_Two",
        size=(player_box_width, player_box_length, player_box_height),
        position=(0.0, player_box_length, player_box_height * layer_idx),
        lid=LidBuilder(
            text="Player",
            label_mode=LabelMode.FRAMED,
            label_shape=LabelShape.SCROLL,
            label_finial=LabelFinial.SCROLLWORK,
            font=NAVORIA_FONT,
            pattern=NAVORIA_PATTERN,
            text_color=player_ink,
            frame_color=Color(color_name),
            logo=str(ASSETS / f"explorer_{faction_key}.svg"),
            logo_color=player_ink,
            logo_position="left",
            label_logo_size_mm=14.0,
        ),
    ).compartment(
        "Explorers",
        size=(player_inner_w, player_inner_l),
        position=(0.0, 0.0),
        elements=_player_two_elements(faction_key),
        allocates={"Favor Markers": 4, "Exploration Markers": 3},
    )

# ── Column 1 Front: Favour Box & 3 Stuff Boxes (Y = 0 .. 78) ──────
favour_box = project.box(
    BoxType.CAP,
    "FavourBox",
    size=(favour_box_width, favour_box_length, favour_box_height),
    position=(player_box_width, 0.0, 0.0),
    lid=LidBuilder(
        text="Favours",
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.SCROLL,
        label_finial=LabelFinial.SCROLLWORK,
        font=NAVORIA_FONT,
        pattern=NAVORIA_PATTERN,
        text_color=Color("white"),
        frame_color=Color("darkorange"),
        logo=str(ASSETS / "favour_tile.svg"),
        logo_color=Color("white"),
        logo_position="left",
        label_logo_size_mm=16.0,
    ),
)
favour_box.compartment(
    "Favours",
    size=(favour_inner_w, favour_inner_l),
    position=(0.0, 0.0),
    elements=_favour_elements(),
    component="Favour Tiles",
    count=num_favour_tiles,
)

for idx, (label, text, color_name, icon_file, comp_name) in enumerate([
    ("StuffBox_Swords", "Swords", "slategray", "sword.svg", "Sword Goods Tokens"),
    ("StuffBox_Apples", "Apples", "crimson", "apple.svg", "Apple Goods Tokens"),
    ("StuffBox_Crystals", "Crystals", "deepskyblue", "crystal.svg", "Crystal Goods Tokens"),
]):
    project.box(
        BoxType.SLIDING,
        label,
        size=(stuff_box_width, stuff_box_length, stuff_box_height),
        position=(player_box_width + stuff_box_width * idx, 0.0, favour_box_height),
        lid=LidBuilder(
            text=text,
            label_mode=LabelMode.FRAMED,
            label_shape=LabelShape.RIBBON,
            label_finial=LabelFinial.SCROLLWORK,
            font=NAVORIA_FONT,
            pattern=NAVORIA_PATTERN,
            text_color=Color("white"),
            frame_color=Color(color_name),
            logo=str(ASSETS / icon_file),
            logo_color=Color("white"),
            logo_position="left",
            label_logo_size_mm=14.0,
        ),
    ).compartment(
        "Tokens",
        holds_pieces=True,
        rounded_corners=wall_thickness,
        component=comp_name,
        count=18,
    )

# ── Column 1 Middle: Adventure Cards Box (Y = 78 .. 152.5) ────────
project.box(
    BoxType.SLIDING,
    "CardBox",
    size=(card_box_width, card_box_length, card_box_height),
    position=(player_box_width, favour_box_length, 0.0),
    lid=LidBuilder(
        text="Cards",
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.RIBBON,
        label_finial=LabelFinial.SCROLLWORK,
        font=NAVORIA_FONT,
        pattern=NAVORIA_PATTERN,
        text_color=Color("white"),
        frame_color=Color("navy"),
    ),
).compartment(
    "AdventureCards",
    cut=FingerCut.SCOOP,
    is_card=True,
    allocates={"Adventure Cards": 60, "Player Reference Cards": 4},
)

# ── Column 1 Back: Open Drawing Bag Tray (Y = 152.5 .. 266) ───────
project.box(
    BoxType.NO_LID,
    "BagBox",
    size=(bag_box_width, bag_box_length, bag_box_height),
    position=(player_box_width, favour_box_length + card_box_length, 0.0),
).compartment(
    "BagAndBits",
    holds_pieces=True,
    rounded_corners=wall_thickness,
    allocates={"Cloth Draw Bag": 1, "Action Tokens": 15},
)

# ── Export ────────────────────────────────────────────────────────
if __name__ == "__main__":
    run(project)
