# SPDX-License-Identifier: Apache-2.0
"""Tests for automatic high-contrast lid label plaques and icon colours."""

from __future__ import annotations

from pathlib import Path

from pybosl2 import Color

from pyboxbuilder import LabelMode, LabelShape, LidBuilder
from pyboxbuilder.cli import find_examples, load_project
from pyboxbuilder.lid.color_layers import (
    MIN_LABEL_CONTRAST,
    contrast_ratio,
    contrasting_logo_color,
    contrasting_plaque_color,
    relative_luminance,
)
from pyboxbuilder.lid.decorate import _with_accent_colors
from pyboxbuilder.preview import lid_color, stable_color


def test_wcag_luminance_and_contrast_basics() -> None:
    """Black vs white is 21:1; identical colours are 1:1."""
    assert relative_luminance(Color("black")) == 0.0
    assert relative_luminance(Color("white")) == 1.0
    assert abs(contrast_ratio(Color("black"), Color("white")) - 21.0) < 1e-6
    assert contrast_ratio(Color("red"), Color("red")) == 1.0


def test_shaped_framed_lid_gets_contrasting_plaque_and_logo() -> None:
    """White text + white logo on a light lid automatically get a dark plaque and contrasting icon."""
    lid = LidBuilder(
        text="Deck",
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.OVAL,
        text_color=Color("white"),
        frame_color=Color("teal"),
        logo="icon.svg",
        logo_color=Color("white"),
    )
    resolved = _with_accent_colors(lid, Color("#e5e698"))
    assert resolved.label_background_color is not None
    assert resolved.text_color is not None
    assert resolved.logo_color is not None
    assert contrast_ratio(resolved.text_color, resolved.label_background_color) >= MIN_LABEL_CONTRAST
    assert contrast_ratio(resolved.logo_color, resolved.label_background_color) >= MIN_LABEL_CONTRAST
    assert contrast_ratio(resolved.logo_color, resolved.text_color) >= 1.25


def test_frameless_flips_washed_out_white_but_preserves_explicit_red() -> None:
    """Frameless white-on-pastel flips to dark ink, while explicit chromatic red is kept."""
    washed = LidBuilder(text="Goal", label_mode=LabelMode.FRAMELESS, text_color=Color("white"))
    r_washed = _with_accent_colors(washed, Color("#e5e698"))
    assert r_washed.text_color is not None
    assert relative_luminance(r_washed.text_color) < 0.1

    explicit_red = LidBuilder(text="Alert", label_mode=LabelMode.FRAMELESS, text_color=Color("red"))
    r_red = _with_accent_colors(explicit_red, Color("#c8c8c8"))
    assert r_red.text_color is not None
    assert r_red.text_color.rgba[:3] == (1.0, 0.0, 0.0)


def test_contrasting_plaque_and_logo_helpers_handle_light_and_dark() -> None:
    """Helper functions always satisfy >= 4.5:1 contrast for both light and dark inputs."""
    dark_plaque = contrasting_plaque_color(Color("white"), Color("forestgreen"))
    assert contrast_ratio(Color("white"), dark_plaque) >= MIN_LABEL_CONTRAST

    light_plaque = contrasting_plaque_color(Color("black"), Color("navy"))
    assert contrast_ratio(Color("black"), light_plaque) >= MIN_LABEL_CONTRAST

    logo_on_dark = contrasting_logo_color(dark_plaque, Color("white"), Color("forestgreen"))
    assert contrast_ratio(logo_on_dark, dark_plaque) >= MIN_LABEL_CONTRAST

    logo_on_light = contrasting_logo_color(light_plaque, Color("black"), Color("gold"))
    assert contrast_ratio(logo_on_light, light_plaque) >= MIN_LABEL_CONTRAST


def test_all_39_examples_meet_wcag_lid_contrast() -> None:
    """Every lidded box across all 39 examples resolves to >= 4.5:1 text contrast and distinct icon."""
    examples = list(find_examples(Path("boxes")))
    assert len(examples) >= 39
    for path in examples:
        proj = load_project(path)
        for b in proj._boxes:
            if b.lid is None:
                continue
            body_col = b.color if b.color is not None else stable_color(b.label)
            resolved = _with_accent_colors(b.lid.for_mode("mmu"), b.color)
            surface = (
                resolved.label_background_color
                if resolved.label_background_color is not None
                else lid_color(body_col)
            )
            if resolved.text and resolved.text_color is not None:
                cr = contrast_ratio(resolved.text_color, surface)
                assert cr >= MIN_LABEL_CONTRAST, f"{path.stem}/{b.label}: text CR={cr:.2f} < 4.5"
            if resolved.logo is not None and resolved.text_color is not None and resolved.logo_color is not None:
                cr_logo = contrast_ratio(resolved.logo_color, resolved.text_color)
                assert cr_logo >= 1.25, f"{path.stem}/{b.label}: logo/text CR={cr_logo:.2f} < 1.25"


def test_side_logo_reserves_width_and_never_falls_back_to_background() -> None:
    """Long framed labels with logo_position='left' reserve width so image_slot is never dropped."""
    from pyboxbuilder.lid.decorate import _build_label

    lid = LidBuilder(
        text="Money 50-100-200-500",
        label_mode=LabelMode.FRAMED,
        label_shape=LabelShape.DOUBLE_FRAME,
        logo="coin.svg",
        logo_position="left",
        label_logo_size_mm=16.0,
    )
    lbl = _build_label(lid, 216.0, 102.0, "mmu")
    assert lbl is not None
    assert lbl.image_slot is not None
    cx, _cy, w, h = lbl.image_slot
    assert w >= 10.0 and h >= 10.0
    # Left slot sits to the left of the lid center (216 / 2 = 108)
    assert cx < 108.0
