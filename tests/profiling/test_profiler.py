"""Test skeletons for chunktrunk.profiling. Write the bodies yourself."""

import pytest


def test_section_profile_counts_elements_and_tokens() -> None:
    """n_elements and n_tokens match a hand-built section."""
    pytest.skip("TODO")


def test_section_profile_paragraph_stats() -> None:
    """avg and max paragraph tokens are correct; no paragraphs gives 0.0 / 0."""
    pytest.skip("TODO")


def test_section_profile_has_heading_flag() -> None:
    """has_heading is True only for sections opened by a heading."""
    pytest.skip("TODO")


def test_unsupported_signals_are_zero() -> None:
    """table_ratio, code_density and scanned_ratio are 0.0 in v0.1.0."""
    pytest.skip("TODO")


def test_document_profile_heading_depth() -> None:
    """heading_depth is the deepest level present; 0 with no headings."""
    pytest.skip("TODO")


def test_document_profile_heading_coverage() -> None:
    """Coverage = tokens under a real heading / all tokens, in [0, 1]."""
    pytest.skip("TODO")


def test_document_profile_inferred_heading_ratio() -> None:
    """The ratio reflects native vs inferred headings."""
    pytest.skip("TODO")


def test_document_without_headings_has_zero_coverage() -> None:
    """One headless section: coverage 0.0, depth 0."""
    pytest.skip("TODO")


def test_empty_document_does_not_divide_by_zero() -> None:
    """No sections gives an all-zero profile and no exception."""
    pytest.skip("TODO")


def test_document_profile_contains_section_profiles_in_order() -> None:
    """profile.sections matches the input section order."""
    pytest.skip("TODO")


def test_profile_to_dict_is_json_serialisable() -> None:
    """json.dumps(profile.to_dict()) works."""
    pytest.skip("TODO")
