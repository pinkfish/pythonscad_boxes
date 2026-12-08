# SPDX-License-Identifier: Apache-2.0
"""Sphinx configuration for the pyboxbuilder documentation.

The docs are generated from the docstrings (autodoc + autosummary), so there is
no hand-maintained API reference. The ``sphinx_immaterial`` theme provides the
left-hand site navigation and the right-hand "on this page" table of contents.
"""

import os
import sys
from pathlib import Path

_DOCS_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _DOCS_DIR.parent

# Let autodoc import the package from the repo root, and Sphinx import the
# local extensions (stl_viewer, pyboxbuilder_example) from docs/_ext.
sys.path.insert(0, str(_REPO_ROOT))
sys.path.insert(0, str(_DOCS_DIR / "_ext"))

project = "pyboxbuilder"
author = "pinkfish"
copyright = "pyboxbuilder contributors"

# The version comes from the tag (setuptools_scm) when installed, or from the
# PYBOXBUILDER_VERSION env var set by the docs workflow (release tag vs "dev").
def _release() -> str:
    env = os.environ.get("PYBOXBUILDER_VERSION")
    if env:
        return env
    try:
        from importlib.metadata import version as _distribution_version

        return _distribution_version("pyboxbuilder")
    except Exception:
        return "dev"


def _header_version(rel: str) -> str:
    """Format the version label displayed in the docs header.

    Dev builds (``"dev"`` or ``setuptools_scm`` ``*.dev*`` strings) render as
    ``"dev"``; release builds render with a leading ``"v"`` (e.g. ``"v1.2.3"``).
    """
    cleaned = rel.strip()
    if not cleaned or "dev" in cleaned.lower():
        return "dev"
    return cleaned if cleaned.startswith("v") else f"v{cleaned}"


release = _release()
version = release.split("+")[0]
_header_ver = _header_version(release)

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "sphinx.ext.autosectionlabel",
    # The theme itself must be listed as an extension (not just html_theme) so
    # its apidoc integrations — which monkey-patch the Python domain's
    # `initial_data` for synopses — run before the domain is instantiated.
    "sphinx_immaterial",
    "stl_viewer",
    "pyboxbuilder_example",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "_extra"]

# The Material-for-MkDocs-style theme: left nav + right "on this page".
html_theme = "sphinx_immaterial"
html_title = f"pyboxbuilder ({_header_ver})"
html_static_path = ["_static"]
# The exported STL meshes live in _extra/_stl/; listing the parent copies the
# whole _stl/ subdir verbatim to the output root, keeping `_stl/<hash>.stl` URIs valid.
(_DOCS_DIR / "_extra" / "_stl").mkdir(parents=True, exist_ok=True)
(_DOCS_DIR / "_extra" / "_pdf").mkdir(parents=True, exist_ok=True)
html_extra_path = ["_extra"]
html_theme_options = {
    "features": [
        "navigation.top",
        "content.code.copy",
        "search.highlight",
        "toc.follow",
        "toc.sticky",
    ],
    "repo_url": "https://github.com/pinkfish/pythonscad_boxes",
    "repo_name": "pinkfish/pythonscad_boxes",
    "icon": {
        "repo": "fontawesome/brands/github",
    },
    "toc_title": "On this page",
    # No Google Fonts: the docs must build offline and without font downloads.
    "font": False,
}

autosectionlabel_prefix_document = True

# Which autodoc objects appear in the right-hand "on this page" TOC. Methods,
# functions and classes are the navigation the user asked for; parameters,
# attributes, data and modules would only add noise.
object_description_options = [
    ("py:parameter", {"include_in_toc": False}),
    ("py:.*Param", {"include_in_toc": False}),
    ("py:attribute", {"include_in_toc": False}),
    ("py:data", {"include_in_toc": False}),
    ("py:exception", {"include_in_toc": False}),
    ("py:module", {"include_in_toc": False}),
    ("py:class", {"include_in_toc": True}),
    ("py:function", {"include_in_toc": True}),
    ("py:method", {"include_in_toc": True}),
]

# --- autodoc ---------------------------------------------------------------
# Types go in the signature, not a separate line, and members are grouped by
# kind (methods together) so the right-hand TOC reads naturally.
autodoc_typehints = "signature"
autodoc_member_order = "groupwise"
autoclass_content = "class"
autodoc_default_options = {
    "show-inheritance": True,
}

# --- autosummary -----------------------------------------------------------
# Generate one page per module/class/function so the right sidebar lists links
# to each method.
autosummary_generate = True
autosummary_imported_members = False
autosummary_filename_map = {
    "pyboxbuilder.precision.precision": "pyboxbuilder.precision.precision_func",
}

# --- napoleon --------------------------------------------------------------
# The codebase documents with Google-style Args:/Returns: sections.
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = True
napoleon_include_private_with_doc = False
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_use_admonition_for_examples = True
napoleon_use_admonition_for_notes = True

# --- intersphinx -----------------------------------------------------------
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "numpy": ("https://numpy.org/doc/stable/", None),
}

# --- suppress warnings -----------------------------------------------------
# Names re-exported at the package top level (``pyboxbuilder.ScoopSide``) and
# at their defining module (``pyboxbuilder.enums.ScoopSide``) are documented
# twice, so a short-name reference resolves to two targets. Sphinx picks one
# and the doc is correct; the ambiguity is noise. Broken references are a
# different warning type (``ref.class``/``ref.meth``/…), so they are still
# caught by the build's "reference target not found" check.
suppress_warnings = ["ref.python", "misc.highlighting_failure"]

# --- linkcheck -------------------------------------------------------------
# The ``pythonscad-example`` blocks emit relative ``_stl/<hash>.stl`` download
# links to meshes generated at build time; those are assets, not links to
# verify, so linkcheck must not try to resolve them. pythonscad.org frequently
# times out from CI runners and boardgamegeek.com returns HTTP 403 to automated
# linkcheck requests, so treat both as always valid.
linkcheck_ignore = [
    r"_stl/",
    r"_pdf/",
    r"^https?://(www\.)?pythonscad\.org",
    r"^https?://(www\.)?boardgamegeek\.com",
]

# --- nitpicky --------------------------------------------------------------
# Make every unresolved cross-reference an error, so a broken :class:/:meth:/
# :ref: link in a docstring fails the build instead of slipping by as a warning.
nitpicky = True

# References that can never resolve — pybosl2/fpdf ship no inventory, pathlib
# and fpdf types are external, and the builders in the private ``_base`` module
# are not part of the documented API — are whitelisted so a real typo in a link
# to the public API still fails the build.
nitpick_ignore = [
    # pybosl2 geometry types (no py.typed, no intersphinx inventory).
    ("py:class", "Bosl2Solid"),
    ("py:class", "Bosl2Shape2D"),
    ("py:class", "Anchor"),
    ("py:class", "OSProfile"),
    ("py:class", "Color"),
    ("py:class", "pybosl2.Color"),
    ("py:class", "pybosl2.color.Color"),
    ("py:meth", "Path2D.offset_sweep"),
    # External stdlib / third-party types.
    ("py:class", "Path"),
    ("py:class", "FPDF"),
    # Builders in the private builders._base module are not documented.
    ("py:class", "BoxBuilder"),
    ("py:class", "pyboxbuilder.builders._base.BoxBuilder"),
    ("py:class", "FingerHoleBuilder"),
    ("py:class", "pyboxbuilder.builders._base.SlidingLidFields"),
    ("py:class", "Cut"),
    ("py:class", "pyboxbuilder.builders._base.Cut"),
    # Exception types raised across module boundaries.
    ("py:exc", "LayoutError"),
    ("py:exc", "PackingError"),
    ("py:exc", "MissingDependencyError"),
    # Module-level constants referenced by name, not part of the API reference.
    ("py:data", "DEFAULT_THROAT_RADIUS_MM"),
    ("py:data", "MIN_TEXT_HEIGHT_MM"),
    ("py:data", "MAX_TEXT_HEIGHT_MM"),
    ("py:data", "BORDER_MARGIN_MM"),
    ("py:data", "PATTERN_BORDER_MM"),
    ("py:data", "DEFAULT_WEB_MM"),
    ("py:data", "pyboxbuilder.lid.pattern.DEFAULT_WEB_MM"),
    ("py:data", "EXPORT_FN"),
    ("py:data", "pyboxbuilder.precision.EXPORT_FN"),
    ("py:data", "EXPORT_FN_ENV"),
    ("py:data", "SLIPOVER_GAP_MAX_MM"),
    ("py:data", "SLIPOVER_GAP_MIN_MM"),
    ("py:data", "STRIPED_GRID_COLOR"),
    ("py:data", "TEXT_COLOR"),
    ("py:data", "pyboxbuilder.lid.decorate.LABEL_CLEARANCE_MM"),
    # Project methods referenced without full submodule path.
    ("py:class", "pyboxbuilder.project.Project"),
    ("py:meth", "pyboxbuilder.Project.show"),
    ("py:meth", "pyboxbuilder.project.Project.show"),
    ("py:meth", "pyboxbuilder.project.Project.export"),
    ("py:meth", "pyboxbuilder.project.Project.build"),
    # Short type-annotation names — classes imported under TYPE_CHECKING so
    # autodoc has no runtime name to link them to.
    ("py:class", "CompartmentPlacement"),
    ("py:class", "pyboxbuilder.compartments.layout.CompartmentPlacement"),
    ("py:obj", "pyboxbuilder.compartments.layout.CompartmentPlacement"),
    ("py:class", "Node"),
    ("py:class", "Build"),
    ("py:class", "ExportResult"),
    ("py:class", "CutProfile"),
    ("py:class", "CompartmentBuilder"),
    ("py:class", "BoxPacking"),
    ("py:class", "pyboxbuilder.packing.layout.PackingError"),
    ("py:exc", "pyboxbuilder.packing.layout.PackingError"),
    ("py:attr", "Piece.solid"),
    # Architecture modernization types and aliases
    ("py:class", "ResolvedBoxSpec"),
    ("py:class", "pyboxbuilder.box.spec.ResolvedBoxSpec"),
    ("py:class", "UnresolvedBoxSpec"),
    ("py:class", "pyboxbuilder.box.spec.UnresolvedBoxSpec"),
    ("py:exc", "GeometryValidationError"),
    ("py:class", "GeometryValidationError"),
    ("py:class", "pyboxbuilder.box.validation.GeometryValidationError"),
    ("py:class", "ProjectManifest"),
    ("py:class", "LayoutCompiler"),
    ("py:class", "GeometryPipeline"),
    ("py:class", "GeometryValidator"),
]
