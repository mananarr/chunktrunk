"""Test skeletons for chunktrunk.strategies.hierarchical. Write the bodies yourself."""

import pytest


def test_small_section_is_one_chunk_with_heading() -> None:
    """A section that fits the limit becomes one chunk that starts with its heading."""
    pytest.skip("TODO")


def test_large_section_is_packed_from_whole_elements() -> None:
    """Chunk borders fall between elements, never inside one (when elements fit the limit)."""
    pytest.skip("TODO")


def test_oversized_element_is_split() -> None:
    """A single paragraph over the limit is split via the splitter."""
    pytest.skip("TODO")


def test_heading_is_never_an_orphan() -> None:
    """A heading is never the last element of a chunk when body text follows it."""
    pytest.skip("TODO")


def test_overlap_is_zero_by_default() -> None:
    """Consecutive chunks of one section do not overlap in offsets."""
    pytest.skip("TODO")


def test_tiny_trailing_chunk_is_merged() -> None:
    """A final chunk under min_chunk_tokens is merged into the previous one."""
    pytest.skip("TODO")


def test_chunk_pages_span_page_break() -> None:
    """A chunk spanning two pages has page_start < page_end."""
    pytest.skip("TODO")


def test_chunk_offsets_round_trip() -> None:
    """chunk.text == doc.text[char_start:char_end] for every chunk."""
    pytest.skip("TODO")


def test_section_path_and_element_ids_are_set() -> None:
    """Chunks carry the section's path and the ids of the elements they contain."""
    pytest.skip("TODO")


def test_metadata_strategy_name_is_hierarchical() -> None:
    """Every chunk has strategy == 'hierarchical'."""
    pytest.skip("TODO")


def test_heading_only_section_gives_one_small_chunk() -> None:
    """A section with only a heading yields one chunk (or merges, per your documented policy)."""
    pytest.skip("TODO")
