"""Test skeletons for chunktrunk.strategies.base registry. Write the bodies yourself."""

import pytest


def test_builtin_strategies_are_registered() -> None:
    """available_strategies() contains 'fixed', 'recursive' and 'hierarchical'."""
    pytest.skip("TODO")


def test_get_strategy_class_returns_class_by_name() -> None:
    """get_strategy_class('fixed') is FixedStrategy."""
    pytest.skip("TODO")


def test_unknown_strategy_raises_key_error_with_names() -> None:
    """The error message lists the available strategy names."""
    pytest.skip("TODO")


def test_duplicate_registration_raises() -> None:
    """Registering a second class with an existing name raises ValueError."""
    pytest.skip("TODO")


def test_build_chunk_populates_all_metadata() -> None:
    """_build_chunk fills text, token_count, doc_id, pages, offsets, ids, hash and section_path."""
    pytest.skip("TODO")


def test_build_chunk_text_matches_document_slice() -> None:
    """chunk.text == doc.text[chunk.char_start:chunk.char_end]."""
    pytest.skip("TODO")
