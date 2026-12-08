# SPDX-License-Identifier: Apache-2.0
"""Tests for Sphinx documentation header versioning in docs/conf.py."""

import importlib.util
import os
import unittest
from pathlib import Path
from unittest import mock

_CONF_PATH = Path(__file__).resolve().parents[2] / "docs" / "conf.py"


def _load_conf(env_version: str | None) -> object:
    env_patch = {"PYBOXBUILDER_VERSION": env_version} if env_version is not None else {}
    with mock.patch.dict(os.environ, env_patch, clear=False):
        if env_version is None:
            os.environ.pop("PYBOXBUILDER_VERSION", None)
        spec = importlib.util.spec_from_file_location("_test_docs_conf", _CONF_PATH)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module


class TestDocsHeaderVersion(unittest.TestCase):
    """Verify dev builds show 'dev' and prod builds show the release version in the header."""

    def test_dev_env_shows_dev_in_header(self) -> None:
        conf = _load_conf("dev")
        self.assertEqual(conf.html_title, "pyboxbuilder (dev)")

    def test_scm_dev_version_shows_dev_in_header(self) -> None:
        conf = _load_conf("0.3.1.dev42+gabcdef")
        self.assertEqual(conf.html_title, "pyboxbuilder (dev)")

    def test_release_version_without_v_shows_version_in_header(self) -> None:
        conf = _load_conf("1.2.3")
        self.assertEqual(conf.html_title, "pyboxbuilder (v1.2.3)")

    def test_release_version_with_v_does_not_double_prefix(self) -> None:
        conf = _load_conf("v1.2.3")
        self.assertEqual(conf.html_title, "pyboxbuilder (v1.2.3)")
