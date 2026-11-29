"""Test skeletons for chunktrunk.strategies.recursive. Write the bodies yourself."""

import pytest


def test_short_section_gives_one_chunk() -> None:
    """A section under the size limit becomes exactly one chunk."""
    pytest.skip("TODO")


def test_prefers_paragraph_boundaries() -> None:
    """Chunk borders fall on paragraph breaks when the paragraphs fit the limit."""
    pytest.skip("TODO")


def test_small_pieces_are_merged_up_to_the_limit() -> None:
    """Many tiny paragraphs are packed together rather than one chunk each."""
    pytest.skip("TODO")


def test_oversized_paragraph_is_split_at_sentences() -> None:
    """A paragraph larger than the limit is split on sentence ends, not mid-sentence."""
    pytest.skip("TODO")


def test_chunks_respect_token_limit() -> None:
    """No chunk exceeds config.chunk_size_tokens()."""
    pytest.skip("TODO")


def test_chunk_offsets_round_trip() -> None:
    """chunk.text == doc.text[char_start:char_end] for non-overlapping chunks."""
    pytest.skip("TODO")


def test_does_not_merge_across_sections() -> None:
    """Chunks never contain text from two different sections."""
    pytest.skip("TODO")


def test_metadata_strategy_name_is_recursive() -> None:
    """Every chunk has strategy == 'recursive'."""
    pytest.skip("TODO")


def test_deterministic_output() -> None:
    """Two runs give identical chunk ids and hashes."""
    pytest.skip("TODO")
