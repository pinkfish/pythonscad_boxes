#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Railways of the World board game insert.

BoardGameGeek: https://boardgamegeek.com/boardgame/39294/railways-of-the-world
Ports `examples/railways_of_the_world.scad` to the pyboxbuilder Project API.
"""

from __future__ import annotations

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
    ElementShape,
    FingerCut,
    LabelFinial,
    LabelMode,
    LabelShape,
    LidBuilder,
    PatternBuilder,
    PatternType,
    Project,
    StackableMode,
    centered,
    pack_into_compartment,
    run,
)

SVG_DIR = Path(__file__).parent / "svg"

# ── Game Box & Global Dimensions ──────────────────────────────────
box_width = 310.0
box_length = 385.0
box_height = 100.0
total_board_thickness = 22.0

wall_thickness = 2.0
lid_thickness = 3.0
floor_thickness = 2.0

card_width = 68.0
card_length = 92.0
bond_width = 59.0
bond_length = 78.0
bond_card_thickness = 17.0

train_card_width = 58.0
train_card_length = 90.0
train_card_thickness = 2.5

crossing_height = 14.0
crossing_length = 34.0

silo_piece_width = 22.0
silo_piece_height = 43.0
mine_height = 27.0
mine_width = 21.0
roundhouse_height = 40.0
roundhouse_total_width = 90.0

single_card_thickness = 0.6

money_thickness = 10.0
money_length = 134.0
money_width = 62.0

tile_width = 29.0
tile_radius = tile_width / 2.0 / math.cos(math.radians(30))
tile_thickness = 2.0

sweden_bonus_length = 35.5
sweden_bonus_width = 16.5
australia_switch_track_token_radius = 8.5
player_marker_diameter = 15.5
player_marker_thickness = 5.0

# Card counts
eastern_us_cards = 12 + 31 + 6 + 2   # 51
mexico_cards = 12 + 38 + 5 + 4       # 59
europe_cards = 10 + 29 + 5           # 44
western_us_cards = 12 + 38 + 6       # 56
great_britan_cards = 10 + 27 + 5     # 42
north_america_cards = 24 + 50 + 12   # 86
portugal_cards = 10 + 34 + 4         # 48
australia_cards = 63 + 15 + 6        # 84
sweden_cards = 12 + 43               # 55

inner_wall = 1.5


def card_box_width_calc(num_cards: int) -> float:
    return num_cards * single_card_thickness + wall_thickness * 2


all_boxes_height = card_width + wall_thickness + lid_thickness  # 73.0
card_box_width = card_length + wall_thickness * 2 + 1.0          # 97.0

eastern_us_card_box_length = card_box_width_calc(eastern_us_cards) + inner_wall + bond_card_thickness + 0.5  # 53.6

player_box_width = (box_length - card_box_width - 2.0) / 3.0  # 95.333
player_box_plastic_extra_length = (
    train_card_width + silo_piece_height * 2.0 + roundhouse_height + inner_wall * 2.0 + wall_thickness * 2.0
)  # 191.0
player_box_height = silo_piece_width + lid_thickness * 2.0  # 28.0
player_box_length = train_card_width + wall_thickness * 2.0 + 7.4  # 69.4
player_box_small_height = player_box_height * 2.0 / 3.0  # 18.667

top_section_height = all_boxes_height - player_box_height * 2.0  # 17.0
top_section_width = box_length - card_box_width - 2.0            # 286.0

money_section_width = money_width + 1.5 + wall_thickness * 2.0   # 67.5
money_section_length = money_length + 1.5 + wall_thickness * 2.0  # 139.5

hex_box_width = money_section_length                             # 139.5
hex_box_length = tile_width * 5.0 + wall_thickness * 2.0         # 149.0
hex_box_extra_height = (player_box_height * 2.0 - top_section_height * 3.0) / 2.0  # 2.5
hex_box_height = top_section_height + hex_box_extra_height       # 19.5

new_city_box_length = money_section_width                        # 67.5
new_city_box_width = money_section_length                        # 139.5
new_city_extra_length = (hex_box_width - money_section_width * 2.0) / 2.0  # 2.25
new_city_extra_width = hex_box_length - money_section_length     # 9.5

empty_city_width = 47.0
empty_city_length = (player_box_width * 3.0) / 2.0 - 0.5          # 142.5
empty_city_height = player_box_height * 2.0                       # 56.0

player_box_trains_length = box_width - empty_city_width - player_box_plastic_extra_length - 2.0  # 70.0

expansion_area_box_width = (
    box_width - card_box_width_calc(portugal_cards) - money_section_width - 1.0 - new_city_extra_length
)  # 206.45mm

sweden_box_width = expansion_area_box_width                      # 206.45mm
sweden_box_length = empty_city_length                            # 142.5

australia_box_width = expansion_area_box_width                   # 206.45mm
australia_box_length = empty_city_length - 0.5                   # 142.0

# ── Project Definition ─────────────────────────────────────────────
project = Project(
    "Railways of the World",
    game_box_size=(box_width, box_length, box_height),
    wall_thickness=wall_thickness,
    floor_thickness=floor_thickness,
    lid_thickness=lid_thickness,
    clearance_slack=0.0,
    board_thickness=total_board_thickness,
    board_on_bottom=True,
    generate_spacers=True,
    box_defaults={"expandable": False},
    export_backend="sdf",
    sdf_res=6,
)
project.component("Game Map Boards", 5, kind="board")
project.define_cards(
    "Eastern US Operations Cards",
    eastern_us_cards,
    size=(card_width, card_length),
    thickness=single_card_thickness,
)
project.define_cards(
    "Bond Cards",
    40,
    size=(bond_width, bond_length),
    thickness=bond_card_thickness / 40.0,
)
project.define_cards(
    "Australia Expansion Cards",
    australia_cards,
    size=(card_width, card_length),
    thickness=single_card_thickness,
)
project.define_cards(
    "Sweden Expansion Cards",
    sweden_cards,
    size=(card_width, card_length),
    thickness=single_card_thickness,
)
project.define_cards(
    "Mexico Expansion Cards",
    mexico_cards,
    size=(card_width, card_length),
    thickness=single_card_thickness,
)
project.define_cards(
    "Portugal Expansion Cards",
    portugal_cards,
    size=(card_width, card_length),
    thickness=single_card_thickness,
)
project.define_piece("Empty City Markers", 30, bulk=True)
project.define_piece("Player Train Miniatures", 25 * 6, bulk=True)
project.define_cards(
    "Player Locomotive Cards",
    4 * 6,
    size=(train_card_width, train_card_length),
    thickness=train_card_thickness,
)
project.define_piece(
    "Player Score Markers",
    1 * 6,
    diameter=player_marker_diameter,
    thickness=player_marker_thickness,
)
project.define_tile(
    "Base Track Hex Tiles",
    134,
    size=(tile_width, tile_width, tile_thickness),
    bulk=True,
)
project.define_piece(
    "Paper Currency Bills",
    100,
    size=(money_width, money_length, money_thickness / 100.0),
    bulk=True,
)
project.define_tile(
    "New City Hex Tiles",
    8,
    diameter=tile_width,
    thickness=tile_thickness,
    bulk=True,
)
project.define_piece("New City Markers", 10, bulk=True)
project.define_tile(
    "Australia Track Hex Tiles",
    20,
    size=(tile_width, tile_width, tile_thickness),
    bulk=True,
)
project.define_tile(
    "Australia Bonus Tiles",
    4,
    size=(sweden_bonus_width, sweden_bonus_length, tile_thickness),
)
project.define_piece(
    "Australia Switch Track Tokens",
    8,
    diameter=australia_switch_track_token_radius * 2.0,
    thickness=tile_thickness,
    bulk=True,
)
project.define_tile(
    "Sweden Track Hex Tiles",
    18,
    size=(tile_width, tile_width, tile_thickness),
    bulk=True,
)
project.define_tile(
    "Sweden Bonus Tiles",
    4,
    size=(sweden_bonus_width, sweden_bonus_length, tile_thickness),
    bulk=True,
)
project.board(
    "Game Map Boards",
    size=(box_width, box_length, total_board_thickness),
    position=(0.0, 0.0, 0.0),
    count=5,
    component="Game Map Boards",
    notes="Folded map boards stored flat underneath the insert",
)

ROTW_PATTERN = PatternBuilder(PatternType.TUMBLING_BLOCKS)
ROTW_FONT = "Georgia:style=Bold"


def _lid(
    text: str,
    *,
    text_color: str = "black",
    logo: str | None = None,
) -> LidBuilder:
    return LidBuilder(
        text=text,
        logo=logo,
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.CORNER_STUD,
        label_finial=LabelFinial.SPEAR,
        font=ROTW_FONT,
        pattern=ROTW_PATTERN,
        text_color=Color(text_color),
    )


def _inner_size(box_size: tuple[float, float, float]) -> tuple[float, float]:
    return (box_size[0] - wall_thickness * 2.0, box_size[1] - wall_thickness * 2.0)


# ── 1. Card Boxes ──────────────────────────────────────────────────
# Eastern US Card Box
card_eastern_us_size = (eastern_us_card_box_length, card_box_width, all_boxes_height)
project.box(
    BoxType.SLIDING,
    "CardBoxEasternUS",
    size=card_eastern_us_size,
    lid=_lid("Eastern US"),
    color=Color("purple"),
).compartment(
    "CardsAndBonds",
    elements=pack_into_compartment(
        [
            # Main Eastern US cards compartment
            centered(
                None,
                (0.0, 0.0),
                (
                    card_box_width_calc(eastern_us_cards) - wall_thickness * 2.0,
                    card_box_width - wall_thickness * 2.0,
                ),
                pull_out=True,
                pull_out_width=25.0,
                pull_out_depth=(all_boxes_height - lid_thickness) / 2.0,
            ),
            # Bond cards compartment
            centered(
                None,
                (0.0, 0.0),
                (bond_card_thickness, bond_length),
                depth=bond_width + wall_thickness,
                z_offset=card_width - bond_width,
                pull_out=True,
                pull_out_width=13.0,
            ),
        ],
        _inner_size(card_eastern_us_size),
        spacing=inner_wall,
        min_spacing=inner_wall,
        allow_rotate=False,
    ),
    allocates={
        "Eastern US Operations Cards": eastern_us_cards,
        "Bond Cards": 40,
    },
)

# Australia Card Box
card_aus_len = card_box_width_calc(australia_cards)
project.box(
    BoxType.SLIDING,
    "CardBoxAustralia",
    size=(card_aus_len, card_box_width, all_boxes_height),
    lid=_lid(
        "Australia",
        logo=str(SVG_DIR / "australia.svg") if (SVG_DIR / "australia.svg").is_file() else None,
    ),
    color=Color("purple"),
).compartment(
    "Cards",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Australia Expansion Cards",
    count=australia_cards,
)

# Sweden Card Box
card_swe_len = card_box_width_calc(sweden_cards)
project.box(
    BoxType.SLIDING,
    "CardBoxSweden",
    size=(card_swe_len, card_box_width, all_boxes_height),
    lid=_lid(
        "Sweden",
        logo=str(SVG_DIR / "sweden.svg") if (SVG_DIR / "sweden.svg").is_file() else None,
    ),
    color=Color("purple"),
).compartment(
    "Cards",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Sweden Expansion Cards",
    count=sweden_cards,
)

# Mexico Card Box
card_mex_len = card_box_width_calc(mexico_cards)
project.box(
    BoxType.SLIDING,
    "CardBoxMexico",
    size=(card_mex_len, card_box_width, all_boxes_height),
    lid=_lid("Mexico"),
    color=Color("purple"),
).compartment(
    "Cards",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Mexico Expansion Cards",
    count=mexico_cards,
)

# Portugal Card Box
card_por_len = card_box_width_calc(portugal_cards)
project.box(
    BoxType.SLIDING,
    "CardBoxPortugal",
    size=(card_por_len, card_box_width, all_boxes_height),
    lid=_lid(
        "Portugal",
        logo=str(SVG_DIR / "portugal_castle.svg") if (SVG_DIR / "portugal_castle.svg").is_file() else None,
    ),
    color=Color("purple"),
).compartment(
    "Cards",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Portugal Expansion Cards",
    count=portugal_cards,
)

# ── 2. Empty City Boxes ────────────────────────────────────────────
for idx in (1, 2):
    project.box(
        BoxType.SLIDING,
        f"EmptyCityBox{idx}",
        size=(empty_city_width, empty_city_length, empty_city_height),
        lid=_lid("Empty City"),
        color=Color("purple"),
    ).compartment(
        "Markers",
        holds_pieces=True,
        rounded_corners=wall_thickness,
        component="Empty City Markers",
        count=15,
    )

# ── 3. Player Boxes ────────────────────────────────────────────────
PLAYER_COLORS = ["red", "blue", "green", "yellow", "black", "purple"]

# 6 Train Miniature Boxes
for color_name in PLAYER_COLORS:
    project.box(
        BoxType.SLIDING,
        f"PlayerBoxTrains_{color_name}",
        size=(player_box_trains_length, player_box_width, player_box_height),
        lid=_lid("Trains"),
        color=Color(color_name if color_name != "black" else "gray"),
        stackable=StackableMode.PYRAMIDS,
    ).compartment(
        "Trains",
        holds_pieces=True,
        rounded_corners=wall_thickness,
        component="Player Train Miniatures",
        count=25,
    )

# 6 Player Card & Marker Boxes
for color_name in PLAYER_COLORS:
    player_box_size = (player_box_length, player_box_width, player_box_small_height)
    project.box(
        BoxType.CAP,
        f"PlayerBox_{color_name}",
        size=player_box_size,
        lid=_lid("Player"),
        color=Color(color_name if color_name != "black" else "gray"),
    ).compartment(
        "CardsAndMarker",
        elements=pack_into_compartment(
            [
                (
                    # Locomotive card well
                    centered(
                        None,
                        (0.0, 0.0),
                        (train_card_width, train_card_length),
                        depth=train_card_thickness * 4.0 + 1.0,
                        pull_out=True,
                        pull_out_width=25.0,
                    ),
                    # Player score marker well (stacked above card well)
                    centered(
                        None,
                        (0.0, 0.0),
                        (player_marker_diameter + 0.5, player_marker_diameter + 0.5),
                        shape=ElementShape.CIRCLE,
                        depth=player_marker_thickness + 2.0,
                        z_offset=train_card_thickness * 4.0 + 1.0,
                        pull_out=True,
                        pull_out_width=15.0,
                    ),
                ),
            ],
            _inner_size(player_box_size),
            allow_rotate=False,
        ),
        allocates={
            "Player Locomotive Cards": 4,
            "Player Score Markers": 1,
        },
    )

# ── 4. Track Hex Boxes (2 boxes) ───────────────────────────────────
for i in range(2):
    project.box(
        BoxType.CAP,
        f"HexBox{i + 1}",
        size=(hex_box_width, hex_box_length, hex_box_height),
        lid=_lid("Tracks"),
        color=Color("purple"),
    ).compartment(
        "HexGrid",
        cut=FingerCut.SCOOP,
        component="Base Track Hex Tiles",
        count=67,
    )

# ── 5. Money Box & New City Box ────────────────────────────────────
project.box(
    BoxType.SLIDING,
    "MoneyBox",
    size=(money_section_width + new_city_extra_length, money_section_length + new_city_extra_width, top_section_height),
    lid=_lid("Money"),
    color=Color("purple"),
).compartment(
    "Money",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Paper Currency Bills",
    count=100,
)

new_city_box_size = (
    money_section_width + new_city_extra_length,
    money_section_length + new_city_extra_width,
    top_section_height,
)
project.box(
    BoxType.CAP,
    "NewCityBox",
    size=new_city_box_size,
    lid=_lid("New Cities"),
    color=Color("purple"),
).compartment(
    "NewCities",
    elements=pack_into_compartment(
        [
            # Hex cutouts for New City tiles
            centered(
                None,
                (0.0, 0.0),
                (tile_width, tile_width),
                shape=ElementShape.CIRCLE,
                depth=tile_thickness * 4.25,
                pull_out=True,
            ),
            centered(
                None,
                (0.0, 0.0),
                (tile_width, tile_width),
                shape=ElementShape.CIRCLE,
                depth=tile_thickness * 4.25,
                pull_out=True,
            ),
            # Token compartment
            centered(
                None,
                (0.0, 0.0),
                (41.0, 15.5),
                depth=10.0,
                pull_out=True,
            ),
        ],
        _inner_size(new_city_box_size),
    ),
    allocates={
        "New City Hex Tiles": 8,
        "New City Markers": 10,
    },
)

# ── 6. Expansion Boxes ─────────────────────────────────────────────
# Australia Expansion Box
australia_box_size = (australia_box_width, australia_box_length, top_section_height)
project.box(
    BoxType.CAP,
    "AustraliaBox",
    size=australia_box_size,
    lid=_lid(
        "Australia",
        text_color="blue",
        logo=str(SVG_DIR / "australia.svg") if (SVG_DIR / "australia.svg").is_file() else None,
    ),
    color=Color("purple"),
).compartment(
    "AustraliaExpansion",
    elements=pack_into_compartment(
        [
            # 5x4 Hex grid compartment for Australia tracks
            centered(
                None,
                (0.0, 0.0),
                (australia_box_width - wall_thickness * 2.0, 70.0),
                pull_out=True,
            ),
            # Bonus tiles
            centered(
                None,
                (0.0, 0.0),
                (sweden_bonus_width, sweden_bonus_length),
                depth=tile_thickness * 4.5,
                pull_out=True,
            ),
            # Switch track token wells
            *[
                centered(
                    None,
                    (0.0, 0.0),
                    (australia_switch_track_token_radius * 2.0, australia_switch_track_token_radius * 2.0),
                    shape=ElementShape.CIRCLE,
                    depth=tile_thickness * 2.4,
                    pull_out=True,
                )
                for _ in range(4)
            ],
        ],
        _inner_size(australia_box_size),
    ),
    allocates={
        "Australia Track Hex Tiles": 20,
        "Australia Bonus Tiles": 4,
        "Australia Switch Track Tokens": 8,
    },
)

# Sweden Expansion Box
sweden_box_size = (sweden_box_width, sweden_box_length, top_section_height)
project.box(
    BoxType.CAP,
    "SwedenBox",
    size=sweden_box_size,
    lid=_lid(
        "Sweden",
        text_color="lightblue",
        logo=str(SVG_DIR / "sweden.svg") if (SVG_DIR / "sweden.svg").is_file() else None,
    ),
    color=Color("purple"),
).compartment(
    "SwedenExpansion",
    elements=pack_into_compartment(
        [
            # 6x3 Hex grid compartment for Sweden tracks
            centered(
                None,
                (0.0, 0.0),
                (sweden_box_width - wall_thickness * 2.0, 75.0),
                pull_out=True,
            ),
            # 2 Bonus tile wells
            *[
                centered(
                    None,
                    (0.0, 0.0),
                    (sweden_bonus_width, sweden_bonus_length),
                    depth=tile_thickness * 2.4,
                    pull_out=True,
                )
                for _ in range(2)
            ],
        ],
        _inner_size(sweden_box_size),
    ),
    allocates={
        "Sweden Track Hex Tiles": 18,
        "Sweden Bonus Tiles": 4,
    },
)

# ── 7. Spacers ─────────────────────────────────────────────────────
# Spacers are automatically derived from the leftover 3D space by pyboxbuilder
# (FR-014 / FR-014f) with automatic finger scoops along their longer walls.

project.stack_order("PlayerBoxTrains_red", "PlayerBoxTrains_yellow")
project.stack_order("PlayerBoxTrains_blue", "PlayerBoxTrains_black")
project.stack_order("PlayerBoxTrains_green", "PlayerBoxTrains_purple")

if __name__ == "__main__":
    run(project)
