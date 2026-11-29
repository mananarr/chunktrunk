"""Test skeletons for chunktrunk.loaders.registry. Write the bodies yourself."""

import pytest


def test_register_and_lookup_by_extension() -> None:
    """A registered loader is returned for a matching file path."""
    pytest.skip("TODO")


def test_lookup_is_case_insensitive() -> None:
    """'REPORT.PDF' finds the PDF loader."""
    pytest.skip("TODO")


def test_duplicate_name_raises() -> None:
    """Registering two loaders with the same name raises ValueError."""
    pytest.skip("TODO")


def test_unknown_extension_raises_lookup_error() -> None:
    """A '.xyz' file raises LookupError whose message lists known extensions."""
    pytest.skip("TODO")


def test_available_loaders_lists_names() -> None:
    """available_loaders() includes 'pdf'."""
    pytest.skip("TODO")
