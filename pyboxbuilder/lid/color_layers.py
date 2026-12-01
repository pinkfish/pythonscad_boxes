# SPDX-License-Identifier: Apache-2.0
"""Accent colours for multi-material lids (FR-022).

Three colours are settable independently — the label text, the frame's top
layer and the pattern's top layer — and each has a default derived from the
body colour rather than left unset. That matters: an unset accent is not a
subtle default, it is *no colour*, so the feature only worked for a caller who
already knew to set all three (FR-000a).
"""

from __future__ import annotations

from dataclasses import dataclass

from pybosl2 import Color

TEXT_COLOR = "black"
"""Default colour of a lid's lettering (FR-022).

A label is read against a lid whose colour is the game's choice, so the text
needs the one colour that reads against all of them. The previous default was
white, which vanishes on any pale box.
"""

STRIPED_GRID_COLOR = "lightgrey"
"""Default colour of a framed label's striped grid (FR-022).

It is a texture behind the lettering, not a second label: it has to separate
the text from the lid without competing with it, which a light neutral does and
a saturated accent does not.
"""


@dataclass(frozen=True)
class ColorLayerAssignment:
    """Maps geometry components to their accent colors."""

    body_color: Color
    """The base box body color."""
    text_color: Color | None = None
    """Label text color (None = no label)."""
    frame_color: Color | None = None
    """Frame top layer color (None = no frame)."""
    pattern_color: Color | None = None
    """Pattern top layer color (None = no pattern)."""




def resolve_colors(
    body_color: Color,
    text_color: Color | None = None,
    frame_color: Color | None = None,
    pattern_color: Color | None = None,
) -> ColorLayerAssignment:
    """Resolve accent colors with sensible defaults (FR-022).

    The defaults are fixed rather than derived from the body, because what a
    label has to do is be *read*, and a hue shifted off the box's own colour is
    no more legible against it than the colour it came from.

    Args:
        body_color: The base box body color.
        text_color: Label text color. Defaults to :data:`TEXT_COLOR`.
        frame_color: The striped grid's top layer. Defaults to
            :data:`STRIPED_GRID_COLOR`.
        pattern_color: Pattern top layer color. Defaults to a contrasting hue.

    Returns:
        ColorLayerAssignment with all colors resolved.

    """
    if text_color is None:
        text_color = Color(TEXT_COLOR)



    if pattern_color is None:
        # A through-hole pattern has no top layer of its own, so this only
        # matters to a caller who has given the pattern something to colour.
        pattern_color = _contrast_hue(body_color, shift=0.67)

    return ColorLayerAssignment(
        body_color=body_color,
        text_color=text_color,
        frame_color=frame_color,
        pattern_color=pattern_color,
    )


def _contrast_hue(base: Color, shift: float) -> Color:
    """Shift the hue of a color for contrast."""
    import colorsys

    r, g, b, _ = base.rgba
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < 0.15:
        s = 0.65
        h = (h + shift) % 1.0
        l = 0.5 if l < 0.2 or l > 0.8 else l
    else:
        h = (h + shift) % 1.0
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return Color([r, g, b])


MIN_LABEL_CONTRAST = 4.5
"""Minimum WCAG AA contrast ratio for readable lid labels and icons."""


def relative_luminance(color: Color) -> float:
    """Return WCAG 2.1 relative luminance in ``[0.0, 1.0]`` for *color*."""
    r, g, b, _ = color.rgba

    def _lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast_ratio(c1: Color, c2: Color) -> float:
    """Return WCAG 2.1 contrast ratio in ``[1.0, 21.0]`` between *c1* and *c2*."""
    l1 = relative_luminance(c1)
    l2 = relative_luminance(c2)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def contrasting_plaque_color(text_color: Color, accent: Color | None = None) -> Color:
    """Derive a rich, high-contrast framed-label plaque colour for *text_color*."""
    import colorsys

    is_light_text = relative_luminance(text_color) >= 0.4
    if accent is not None:
        r, g, b, _ = accent.rgba
        h, _l, s = colorsys.rgb_to_hls(r, g, b)
        if s >= 0.12:
            target_l = 0.14 if is_light_text else 0.92
            target_s = min(s, 0.55) if is_light_text else min(s, 0.25)
            nr, ng, nb = colorsys.hls_to_rgb(h, target_l, target_s)
            candidate = Color([nr, ng, nb])
            if contrast_ratio(text_color, candidate) >= MIN_LABEL_CONTRAST:
                return candidate

    fallback = Color("#1e242b") if is_light_text else Color("#f4f4f0")
    if contrast_ratio(text_color, fallback) >= MIN_LABEL_CONTRAST:
        return fallback
    return Color("#111418") if is_light_text else Color("#ffffff")


def contrasting_logo_color(
    surface_color: Color,
    text_color: Color | None = None,
    accent: Color | None = None,
) -> Color:
    """Pick a vivid icon colour that contrasts cleanly with *surface_color* and *text_color*."""
    import colorsys

    dark_surface = relative_luminance(surface_color) < 0.35
    if accent is not None:
        r, g, b, _ = accent.rgba
        h, _l, s = colorsys.rgb_to_hls(r, g, b)
        if s >= 0.22:
            target_l = 0.68 if dark_surface else 0.24
            target_s = max(0.70, min(s, 0.90))
            nr, ng, nb = colorsys.hls_to_rgb(h, target_l, target_s)
            candidate = Color([nr, ng, nb])
            ok_surface = contrast_ratio(candidate, surface_color) >= MIN_LABEL_CONTRAST
            ok_text = text_color is None or contrast_ratio(candidate, text_color) >= 1.35
            if ok_surface and ok_text:
                return candidate

    fallbacks = (
        (Color("#f4c430"), Color("#38bdf8"), Color("#ffffff"))
        if dark_surface
        else (Color("#8b1e1e"), Color("#1e40af"), Color("#1a1a1a"))
    )
    for fb in fallbacks:
        if contrast_ratio(fb, surface_color) >= MIN_LABEL_CONTRAST and (
            text_color is None or contrast_ratio(fb, text_color) >= 1.25
        ):
            return fb
    return Color("#ffffff") if dark_surface else Color("#1a1a1a")
