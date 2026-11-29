"""Test skeletons for chunktrunk.strategies.fixed. Write the bodies yourself."""

import pytest


def test_short_section_gives_one_chunk() -> None:
    """A section under the size limit becomes exactly one chunk."""
    pytest.skip("TODO")


def test_chunks_respect_token_limit() -> None:
    """No chunk exceeds config.chunk_size_tokens()."""
    pytest.skip("TODO")


def test_consecutive_chunks_overlap_by_configured_amount() -> None:
    """Overlap is roughly overlap_tokens('fixed') (10-15% by default)."""
    pytest.skip("TODO")


def test_chunk_offsets_round_trip() -> None:
    """chunk.text == doc.text[char_start:char_end] for every chunk."""
    pytest.skip("TODO")


def test_chunks_stay_inside_section() -> None:
    """Every chunk's offsets lie within [section.char_start, section.char_end]."""
    pytest.skip("TODO")


def test_tiny_trailing_chunk_is_merged() -> None:
    """A final chunk under min_chunk_tokens is merged into the previous one."""
    pytest.skip("TODO")


def test_empty_section_gives_no_chunks() -> None:
    """A section with no text returns []."""
    pytest.skip("TODO")


def test_metadata_strategy_name_is_fixed() -> None:
    """Every chunk has strategy == 'fixed' and section_path copied from the section."""
    pytest.skip("TODO")


def test_deterministic_output() -> None:
    """Two runs give identical chunk ids and hashes."""
    pytest.skip("TODO")
