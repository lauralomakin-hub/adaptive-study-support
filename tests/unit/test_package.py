"""Verify the project package can be imported ."""

import importlib


# Smoke test to verify that the main package can be imported.
def test_package_can_be_imported():
    """Verify that the main package is available."""

    package = importlib.import_module("study_support")

    assert package is not None
