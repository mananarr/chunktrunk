"""Test skeletons for chunktrunk.config. Write the bodies yourself."""

import pytest


def test_defaults_are_valid() -> None:
    """ChunkConfig() constructs without errors."""
    pytest.skip("TODO")


def test_chunk_size_derived_from_model_limit() -> None:
    """With model_max_tokens=512 and size_ratio=0.6 the chunk size is 307."""
    pytest.skip("TODO")


def test_explicit_max_chunk_tokens_wins() -> None:
    """max_chunk_tokens overrides the derived size."""
    pytest.skip("TODO")


def test_overlap_is_zero_for_structure_strategies() -> None:
    """overlap_tokens('hierarchical') == 0 by default."""
    pytest.skip("TODO")


def test_overlap_default_for_size_strategies() -> None:
    """overlap_tokens('fixed') is between 10% and 15% of the chunk size by default."""
    pytest.skip("TODO")


def test_explicit_overlap_ratio_wins() -> None:
    """overlap_ratio overrides the per-strategy default, including 0.0."""
    pytest.skip("TODO")


@pytest.mark.parametrize(
    "field_name",
    ["model_max_tokens", "size_ratio", "overlap_ratio", "min_chunk_tokens", "fallback_candidates"],
)
def test_invalid_values_raise_value_error(field_name: str) -> None:
    """Out-of-range values raise ValueError naming the field."""
    pytest.skip("TODO")


def test_unknown_strategy_name_raises() -> None:
    """strategy='nope' raises ValueError listing the valid names."""
    pytest.skip("TODO")


def test_with_overrides_returns_new_config() -> None:
    """with_overrides changes only the given fields and leaves the original untouched."""
    pytest.skip("TODO")


def test_with_overrides_revalidates() -> None:
    """with_overrides(size_ratio=5) raises ValueError."""
    pytest.skip("TODO")


def test_with_overrides_unknown_field_raises_type_error() -> None:
    """with_overrides(not_a_field=1) raises TypeError."""
    pytest.skip("TODO")
