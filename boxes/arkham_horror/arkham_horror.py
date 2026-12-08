#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Arkham Horror LCG insert.

BoardGameGeek: https://boardgamegeek.com/boardgame/205637/arkham-horror-the-card-game
Ports examples/arkham_horror_tcg.scad to the pyboxbuilder Project API.
Organizes player investigator decks, campaign scenario encounter decks,
tokens, and accessories in modular card and token trays with automated spacers.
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

ASSETS = ROOT / "boxes" / "arkham_horror" / "assets"

# ── Game Box Dimensions ───────────────────────────────────────────
box_width = 242.0
box_length = 283.0
box_height = 75.0

wall_thickness = 3.0
floor_thickness = 2.0
lid_thickness = 3.0

# ── Card & Deck Sizing ────────────────────────────────────────────
card_width = 66.0
card_length = 92.0
single_card_thickness = 0.533  # sleeved / premium card thickness

card_box_width = card_length + wall_thickness * 2.0 + 2.0  # 100.0mm
all_boxes_height = box_height - 2.0                         # 73.0mm

# Core player cards (13 decks/categories, ~250 cards total)
core_player_cards = [
    ("Agnes Baker", 34),
    ("Roland Banks", 34),
    ("Daisy Walker", 34),
    ("Skids O'Toole", 34),
    ("Wendy Adams", 34),
    ("Level 0", 15),
    ("Guardian 1+", 12),
    ("Survivor 1+", 12),
    ("Rogue 1+", 12),
    ("Seeker 1+", 12),
    ("Mystic 1+", 12),
    ("Neutral 1+", 10),
    ("Weaknesses", 10),
]

# Core scenario encounter cards (~120 cards total)
core_scenario_cards = [
    ("The Gathering", 16),
    ("The Midnight Masks", 20),
    ("The Devourer Below", 18),
    ("Chilling Cold", 8),
    ("Cultists", 10),
    ("Ancient Evils", 8),
    ("Ghouls", 7),
    ("Agents", 16),
    ("Rats & Doors", 8),
]

total_player_cards = sum(c[1] for c in core_player_cards)
total_scenario_cards = sum(c[1] for c in core_scenario_cards)

player_box_len = 152.0
scenario_box_len = 128.0

project = Project(
    "ArkhamHorrorLCG",
    game_box_size=(box_width, box_length, box_height),
    wall_thickness=wall_thickness,
    floor_thickness=floor_thickness,
    lid_thickness=lid_thickness,
    clearance_slack=0.0,
    generate_spacers=True,
    export_backend="sdf",
    sdf_res=6,
)

# ── Game Component Inventory (with physical specs) ────────────────
# Cards stand upright along the 140mm box length rather than stacked along Z
project.define_piece(
    "Player & Investigator Cards",
    total_player_cards,
    size=(card_width, card_length),
    thickness=single_card_thickness,
    bulk=True,
    category="Cards",
)
project.define_piece(
    "Campaign Scenario Cards",
    total_scenario_cards,
    size=(card_width, card_length),
    thickness=single_card_thickness,
    bulk=True,
    category="Cards",
)
for _tok_name, _tok_qty in [
    ("Chaos Tokens", 44),
    ("Damage Tokens", 30),
    ("Horror Tokens", 27),
    ("Clue / Doom Tokens", 30),
    ("Resource Tokens", 30),
    ("Investigator Mini Cards & Dials", 7),
    ("Lead Investigator & Standee Markers", 6),
]:
    project.define_piece(_tok_name, _tok_qty, bulk=True)

ARKHAM_PATTERN = PatternBuilder(PatternType.VORONOI)
ARKHAM_LID = LidBuilder(
    label_mode=LabelMode.FRAMED,
    label_shape=LabelShape.ORNATE_FRAME,
    label_finial=LabelFinial.SCROLLWORK,
    font="Georgia:style=Bold",
    pattern=ARKHAM_PATTERN,
    text_color=Color("white"),
    logo_color=Color("white"),
    logo_position="left",
    label_logo_size_mm=16.0,
)

# ── 1. Core Set Player Card Box ────────────────────────────────────
player_box = project.box(
    BoxType.SLIDING,
    "CorePlayerCards",
    size=(card_box_width, player_box_len, all_boxes_height),
    lid=ARKHAM_LID.titled(
        "Core Investigators",
        frame_color=Color("teal"),
        logo=str(ASSETS / "magnifying_glass.svg"),
    ),
    expandable=False,
)
player_box.compartment(
    "Investigators",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Player & Investigator Cards",
    count=total_player_cards,
)

# ── 2. Core Set Campaign Encounter Card Box ────────────────────────
scenario_box = project.box(
    BoxType.SLIDING,
    "CoreScenarioCards",
    size=(card_box_width, scenario_box_len, all_boxes_height),
    lid=ARKHAM_LID.titled(
        "Core Campaign",
        frame_color=Color("midnightblue"),
        logo=str(ASSETS / "elder_sign.svg"),
    ),
    expandable=False,
)
scenario_box.compartment(
    "Encounters",
    is_card=True,
    cut=FingerCut.THROUGH_FLOOR,
    component="Campaign Scenario Cards",
    count=total_scenario_cards,
)

# ── 3. Chaos Token & Resource Token Trays ──────────────────────────
token_box_width = box_width - card_box_width - 2.0  # 140.0mm
token_tray_height = all_boxes_height / 3.0          # ~24.3mm

token_trays: list[tuple[str, str, str, tuple[tuple[str, int], ...]]] = [
    (
        "ChaosTokens",
        "Chaos Tokens",
        "elder_sign.svg",
        (("Chaos Tokens", 11), ("Chaos Tokens", 11), ("Chaos Tokens", 11), ("Chaos Tokens", 11)),
    ),
    (
        "DamageAndHorror",
        "Damage & Horror",
        "skull.svg",
        (("Damage Tokens", 15), ("Damage Tokens", 15), ("Horror Tokens", 14), ("Horror Tokens", 13)),
    ),
    (
        "CluesAndResources",
        "Clues & Resources",
        "magnifying_glass.svg",
        (
            ("Clue / Doom Tokens", 15),
            ("Clue / Doom Tokens", 15),
            ("Resource Tokens", 15),
            ("Resource Tokens", 15),
        ),
    ),
]

for idx, (label, lid_title, icon_file, pocket_allocs) in enumerate(token_trays, start=1):
    tray = project.box(
        BoxType.CAP,
        f"TokenTray{idx}_{label}",
        size=(token_box_width, player_box_len, token_tray_height),
        lid=ARKHAM_LID.titled(
            lid_title,
            frame_color=Color("darkred"),
            logo=str(ASSETS / icon_file),
        ),
    )
    for c_idx, (comp_name, qty) in enumerate(pocket_allocs):
        tray.compartment(
            f"Pocket_{c_idx + 1}",
            width_ratio=0.25,
            holds_pieces=True,
            rounded_corners=wall_thickness,
            component=comp_name,
            count=qty,
        )

# ── 4. Accessory & Encounter Token Tray ────────────────────────────
accessory_box = project.box(
    BoxType.CAP,
    "AccessoryTray",
    size=(token_box_width, scenario_box_len, all_boxes_height / 2.0),
    lid=ARKHAM_LID.titled(
        "Accessories",
        frame_color=Color("darkslategray"),
        logo=str(ASSETS / "elder_sign.svg"),
    ),
)
accessory_box.compartment(
    "MinisAndDials",
    width_ratio=0.5,
    holds_pieces=True,
    rounded_corners=wall_thickness,
    component="Investigator Mini Cards & Dials",
    count=7,
)
accessory_box.compartment(
    "StandsAndMarkers",
    width_ratio=0.5,
    holds_pieces=True,
    rounded_corners=wall_thickness,
    component="Lead Investigator & Standee Markers",
    count=6,
)

# ── Export ────────────────────────────────────────────────────────
if __name__ == "__main__":
    run(project)
