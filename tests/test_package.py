"""Smoke tests for the BizDataKit package."""

from importlib.metadata import version

import bizdatakit


def test_package_import():
    assert bizdatakit is not None


def test_package_version():
    assert bizdatakit.__version__ == version("bizdatakit")
