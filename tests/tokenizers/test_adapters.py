"""Test skeletons for chunktrunk.tokenizers. Write the bodies yourself."""

import pytest


def test_heuristic_empty_string_is_zero() -> None:
    """HeuristicTokenizer().count('') == 0."""
    pytest.skip("TODO")


def test_heuristic_is_monotonic() -> None:
    """Longer text never counts fewer tokens than its prefix."""
    pytest.skip("TODO")


def test_heuristic_is_within_tolerance_of_real_tokenizer() -> None:
    """On a sample paragraph the heuristic is within ~30% of tiktoken (skip if not installed)."""
    pytest.skip("TODO")


def test_heuristic_satisfies_protocol() -> None:
    """isinstance(HeuristicTokenizer(), Tokenizer) is True."""
    pytest.skip("TODO")


def test_tiktoken_counts_known_string() -> None:
    """A known string gives the known cl100k_base count (importorskip tiktoken)."""
    pytest.skip("TODO")


def test_tiktoken_special_token_text_does_not_raise() -> None:
    """Text containing '<|endoftext|>' is counted, not rejected."""
    pytest.skip("TODO")


def test_missing_optional_dependency_gives_install_hint() -> None:
    """Without tiktoken installed, TiktokenTokenizer raises ImportError mentioning the extra."""
    pytest.skip("TODO")


def test_get_tokenizer_none_returns_heuristic() -> None:
    """get_tokenizer(None) returns a HeuristicTokenizer carrying default_max_tokens."""
    pytest.skip("TODO")


def test_get_tokenizer_passes_through_instances() -> None:
    """A Tokenizer instance is returned unchanged."""
    pytest.skip("TODO")


def test_get_tokenizer_parses_prefixed_specs() -> None:
    """'tiktoken:cl100k_base' and 'hf:<model>' dispatch to the right adapter."""
    pytest.skip("TODO")


def test_get_tokenizer_unknown_prefix_raises() -> None:
    """An unknown prefix raises ValueError."""
    pytest.skip("TODO")
