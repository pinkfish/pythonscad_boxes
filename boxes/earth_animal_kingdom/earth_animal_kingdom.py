#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Earth: Animal Kingdom expansion organizer.

BoardGameGeek: https://boardgamegeek.com/boardgameexpansion/442298/earth-animal-kingdom
Rulebook: https://drive.google.com/file/d/1PHFjDS6l_wPHPUFFJlkVph34frAeqWtO/view
Ports examples/earth_animal_kingdom.scad (including all 56 measured animal token
pockets from lib/animal_kingdom_items_layout.scad) to the pyboxbuilder Project API.
Organizes oversized animal tarot cards, animal tokens, canopies, and sprout cubes
with automated spacers.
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
    else ROOT / "boxes" / "earth_animal_kingdom" / "assets"
)

# ── Box & Board Dimensions ────────────────────────────────────────
box_width = 288.0
box_length = 158.0
box_height = 47.0

wall_thickness = 3.0
floor_thickness = 2.0
lid_thickness = 2.0

animal_card_width = 72.0
animal_card_length = 123.0
card_wall_thickness = 2.0
card_box_width = animal_card_width + card_wall_thickness * 2.0  # 76.0mm
card_box_length = animal_card_length + wall_thickness * 2.0     # 129.0mm
card_box_height = 24.0

canopy_box_width = 38.0
canopy_box_length = box_length        # 158.0mm
canopy_box_height = box_height - 2.0  # 45.0mm

animal_box_width = box_width - card_box_width - canopy_box_width  # 174.0mm
animal_box_length = box_length                                    # 158.0mm
animal_box_height = 13.0
animal_wall_thickness = 2.0

sprout_box_width = card_box_width     # 76.0mm
sprout_box_length = card_box_length   # 129.0mm
sprout_box_height = box_height - card_box_height - 2.0  # 21.0mm

project = Project(
    "EarthAnimalKingdom",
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
project.define_cards(
    "Large Animal Cards",
    36,
    size=(animal_card_width, animal_card_length),
    thickness=0.5,
)
project.define_piece("Sprout Cubes", 50, bulk=True)
project.define_piece("Wooden Canopies", 20, bulk=True)
project.define_piece("Animal Habitat Tokens", 56, bulk=True)

ANIMAL_PATTERN = PatternBuilder(PatternType.LEAF)
ANIMAL_FONT = "Georgia:style=Bold"


def _animal_lid(
    text: str,
    frame_color: str,
    *,
    logo_file: str | None = None,
    logo_size: float = 16.0,
) -> LidBuilder:
    return LidBuilder(
        text=text,
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.SCALLOPED,
        label_finial=LabelFinial.FLEURON,
        font=ANIMAL_FONT,
        pattern=ANIMAL_PATTERN,
        text_color=Color("white"),
        frame_color=Color(frame_color),
        logo=str(ASSETS / logo_file) if logo_file is not None else None,
        logo_color=Color("white") if logo_file is not None else None,
        logo_position="left" if logo_file is not None else None,
        label_logo_size_mm=logo_size if logo_file is not None else None,
    )


def _icon_lid(
    logo_file: str,
    icon_color: str,
    *,
    logo_size: float = 38.0,
    border_margin_mm: float | None = None,
) -> LidBuilder:
    """Build an icon-only lid using the official Earth rulebook resource icon."""
    return LidBuilder(
        pattern=ANIMAL_PATTERN,
        logo=str(ASSETS / logo_file),
        logo_color=Color(icon_color),
        label_logo_size_mm=logo_size,
        border_margin_mm=border_margin_mm,
    )


# ── 1. Oversized Animal Cards & Sprout Box ────────────────────────
project.box(
    BoxType.SLIDING,
    "AnimalCardsBox",
    size=(card_box_width, card_box_length, card_box_height),
    wall_thickness=card_wall_thickness,
    lid=_animal_lid("Animal Cards", "maroon"),
    expandable=False,
).compartment(
    "Cards",
    cut=FingerCut.THROUGH_FLOOR,
    is_card=True,
    component="Large Animal Cards",
    count=36,
)

project.box(
    BoxType.CAP,
    "ExpansionSproutBox",
    size=(sprout_box_width, sprout_box_length, sprout_box_height),
    lid=_icon_lid("sprout.svg", "forestgreen", logo_size=38.0),
    expandable=False,
).compartment(
    "Cubes",
    holds_pieces=True,
    rounded_corners=wall_thickness,
    component="Sprout Cubes",
    count=50,
)

# ── 2. Canopy Toppers Box ─────────────────────────────────────────
project.box(
    BoxType.FILAMENT_HINGE,
    "ExpansionCanopyBox",
    size=(canopy_box_width, canopy_box_length, canopy_box_height),
    lid=_icon_lid("canopy.svg", "peru", logo_size=24.0, border_margin_mm=7.0),
    expandable=False,
).compartment(
    "Canopies",
    holds_pieces=True,
    rounded_corners=wall_thickness,
    component="Wooden Canopies",
    count=20,
)

# ── 3. Animal Token Trays (exact 56 pockets from animal_kingdom_items_layout.scad)
animal_token_thickness = 8.0
animal_inner_width = animal_box_width - animal_wall_thickness * 2.0    # 170.0mm
animal_inner_length = animal_box_length - animal_wall_thickness * 2.0  # 154.0mm

# Exact (label, x, y, width, length) pockets from lib/animal_kingdom_items_layout.scad
# (originally packed into 170 x 152mm; shifted +1mm in Y to center in 170 x 154mm).
_ANIMAL_TRAY_LAYOUTS: tuple[tuple[tuple[str, float, float, float, float], ...], ...] = (
    # Tray 1 — 26 animeeples (Layout_container0)
    (
        ("Capybara_3", 40.75, 23.5, 16.5, 32.0),
        ("Capybara_4", 40.75, 58.5, 16.5, 32.0),
        ("Capybara_5", 40.75, 93.5, 16.5, 32.0),
        ("Elephant", 58.75, 3.25, 54.0, 43.5),
        ("Rhino", 114.25, 3.25, 36.0, 64.0),
        ("Pangolin_1", 151.75, 12.25, 16.0, 21.0),
        ("Pangolin_2", 151.75, 36.25, 16.0, 21.0),
        ("Pangolin_3", 151.75, 60.25, 16.0, 21.0),
        ("Pangolin_4", 151.75, 84.25, 16.0, 21.0),
        ("Pangolin_5", 151.75, 108.25, 16.0, 21.0),
        ("Gopher_1", 2.25, 46.75, 17.5, 17.0),
        ("Gopher_2", 2.25, 66.75, 17.5, 17.0),
        ("Gopher_3", 2.25, 86.75, 17.5, 17.0),
        ("Gopher_4", 2.25, 106.75, 17.5, 17.0),
        ("Gopher_5", 2.25, 126.75, 17.5, 17.0),
        ("PolarBear", 58.75, 48.25, 53.0, 36.5),
        ("Cow", 58.75, 86.25, 47.5, 36.5),
        ("Oryx", 107.75, 86.25, 40.0, 39.0),
        ("Crocodile", 21.25, 40.75, 16.0, 85.0),
        ("Goat", 2.25, 3.25, 37.0, 36.0),
        ("Deer", 58.75, 124.25, 47.0, 25.5),
        ("Monkey", 107.75, 126.75, 29.0, 24.0),
        ("Fox", 114.25, 68.75, 35.0, 16.0),
        ("Hoopoe", 21.25, 127.25, 17.0, 16.0),
        ("Jay", 138.25, 126.75, 12.0, 12.5),
        ("Fly", 151.75, 139.75, 11.0, 11.0),
    ),
    # Tray 2 — 30 animeeples (Layout_container1)
    (
        ("Turkey_1", 14.25, 3.25, 25.0, 24.0),
        ("Turkey_2", 42.25, 3.25, 25.0, 24.0),
        ("Turkey_3", 70.25, 3.25, 25.0, 24.0),
        ("Turkey_4", 98.25, 3.25, 25.0, 24.0),
        ("Turkey_5", 126.25, 3.25, 25.0, 24.0),
        ("Capybara_1", 129.75, 50.5, 16.5, 32.0),
        ("Capybara_2", 129.75, 85.5, 16.5, 32.0),
        ("Kangaroo", 2.25, 28.75, 39.0, 37.0),
        ("Gazelle", 42.75, 28.75, 41.0, 35.0),
        ("Eagle", 85.25, 28.75, 43.0, 31.0),
        ("Jaguar", 147.75, 28.75, 20.0, 49.0),
        ("Termite_1", 4.5, 67.25, 12.0, 12.0),
        ("Termite_2", 19.5, 67.25, 12.0, 12.0),
        ("Termite_3", 34.5, 67.25, 12.0, 12.0),
        ("Termite_4", 49.5, 67.25, 12.0, 12.0),
        ("Termite_5", 64.5, 67.25, 12.0, 12.0),
        ("Pig", 80.25, 65.25, 35.0, 24.5),
        ("Peacock", 2.25, 80.75, 30.0, 27.0),
        ("Goanna", 33.75, 80.75, 30.0, 25.0),
        ("SpiderMonkey", 2.25, 109.25, 26.5, 25.0),
        ("Lemur", 30.25, 109.25, 30.0, 22.0),
        ("Snake", 147.75, 79.25, 14.0, 41.5),
        ("Beaver", 54.25, 132.75, 35.0, 15.5),
        ("Goose", 80.25, 91.25, 25.0, 21.0),
        ("Rabbit", 147.75, 122.25, 18.5, 21.0),
        ("Tarsier", 65.25, 80.75, 12.5, 29.0),
        ("Platypus", 2.25, 135.75, 25.0, 14.5),
        ("Quokka", 28.75, 135.75, 24.0, 15.0),
        ("Loon", 106.75, 91.25, 13.0, 26.5),
        ("Chipmunk", 61.75, 113.75, 15.0, 14.0),
    ),
)


def _animal_tray_elements(tray_idx: int) -> tuple[CompartmentElement, ...]:
    """Stepped-depth tray: shallow upper finger clearance + exact measured animal pockets."""
    upper_depth = animal_token_thickness / 2.0  # 4.0mm
    well_depth = animal_token_thickness + 0.5   # 8.5mm (<= 9.0mm interior height)
    elems: list[CompartmentElement] = [
        # Upper rounded clearance terrace (RoundedBoxAllSides inset 1mm, radius=3)
        CompartmentElement(
            shape=ElementShape.ROUNDED_RECT,
            size=(animal_inner_width - 2.0, animal_inner_length - 2.0),
            offset=(1.0, 1.0),
            depth=upper_depth,
            corner_radius=3.0,
            bottom_rounding=2.0,
            pull_out=False,
            label=f"UpperClearance_{tray_idx}",
        )
    ]
    for name, x, y, w, length in _ANIMAL_TRAY_LAYOUTS[tray_idx - 1]:
        elems.append(
            CompartmentElement(
                shape=ElementShape.ROUNDED_RECT,
                size=(w, length),
                offset=(x, y),
                depth=well_depth,
                corner_radius=1.0,
                pull_out=False,
                label=name,
            )
        )
    return tuple(elems)


for tier, tray_items in enumerate(_ANIMAL_TRAY_LAYOUTS):
    a_box = project.box(
        BoxType.CAP,
        f"AnimalTokensBox_{tier + 1}",
        size=(animal_box_width, animal_box_length, animal_box_height),
        wall_thickness=animal_wall_thickness,
        catch_size=0.35,
        lid=_animal_lid(f"Animal Tokens {tier + 1}", "darkgoldenrod", logo_file="paw.svg", logo_size=18.0),
    )
    a_box.compartment(
        f"AnimalTray_{tier + 1}",
        size=(animal_inner_width, animal_inner_length),
        position=(0.0, 0.0),
        elements=_animal_tray_elements(tier + 1),
        component="Animal Habitat Tokens",
        count=len(tray_items),
    )

# ── Export ────────────────────────────────────────────────────────
if __name__ == "__main__":
    run(project)
