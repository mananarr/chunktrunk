"""Test skeletons for chunktrunk.models.chunk. Write the bodies yourself."""

import pytest


def test_normalize_collapses_whitespace() -> None:
    """Runs of spaces/newlines/tabs become one space; ends are stripped."""
    pytest.skip("TODO")


def test_content_hash_ignores_whitespace_changes() -> None:
    """'a  b' and 'a b\\n' give the same content hash."""
    pytest.skip("TODO")


def test_content_hash_differs_for_different_text() -> None:
    """Different normalised text gives different hashes."""
    pytest.skip("TODO")


def test_content_hash_is_stable() -> None:
    """A known input gives a known hex digest (guards against accidental algorithm changes)."""
    pytest.skip("TODO")


def test_chunk_id_is_deterministic() -> None:
    """Same four inputs always give the same id."""
    pytest.skip("TODO")


def test_chunk_id_changes_with_each_input() -> None:
    """Changing doc_id, strategy, char_start or char_end changes the id."""
    pytest.skip("TODO")


def test_chunk_id_delimiter_prevents_collisions() -> None:
    """('a1', start=2) and ('a', start=12)-style inputs do not collide."""
    pytest.skip("TODO")


def test_chunk_rejects_negative_token_count() -> None:
    """token_count < 0 raises ValueError."""
    pytest.skip("TODO")


def test_chunk_rejects_inverted_ranges() -> None:
    """page_end < page_start or char_end < char_start raises ValueError."""
    pytest.skip("TODO")


def test_chunk_dict_round_trip() -> None:
    """Chunk.from_dict(c.to_dict()) == c, including element_type enum and tuples."""
    pytest.skip("TODO")


def test_chunk_to_dict_is_json_serialisable() -> None:
    """json.dumps(c.to_dict()) works."""
    pytest.skip("TODO")
