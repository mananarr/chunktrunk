"""Test skeletons for chunktrunk.splitters.python. Write the bodies yourself."""

import pytest


def test_empty_text_gives_no_spans() -> None:
    """split('') == []."""
    pytest.skip("TODO")


def test_short_text_gives_one_span() -> None:
    """Text under the limit returns a single span covering all of it."""
    pytest.skip("TODO")


def test_no_span_exceeds_max_tokens() -> None:
    """Every span's text has <= max_tokens tokens per the tokenizer."""
    pytest.skip("TODO")


def test_spans_cover_text_without_gaps_when_no_overlap() -> None:
    """With overlap 0, spans are contiguous and cover the text (modulo trimmed whitespace)."""
    pytest.skip("TODO")


def test_prefers_paragraph_boundary() -> None:
    """When a paragraph break exists inside the window, the cut happens there."""
    pytest.skip("TODO")


def test_falls_back_to_sentence_then_whitespace() -> None:
    """Without paragraph breaks the cut lands on a sentence end, else on whitespace."""
    pytest.skip("TODO")


def test_never_cuts_mid_word_when_whitespace_exists() -> None:
    """No span boundary falls inside a word if the window contains any whitespace."""
    pytest.skip("TODO")


def test_unbroken_long_token_is_hard_cut_and_terminates() -> None:
    """A 10k-char string without whitespace is split by hard cuts and the call terminates."""
    pytest.skip("TODO")


def test_overlap_spans_share_tokens() -> None:
    """Consecutive spans overlap by ~overlap_tokens; the next span starts at a word boundary."""
    pytest.skip("TODO")


def test_progress_is_guaranteed() -> None:
    """Span starts are strictly increasing for any input (no infinite loop)."""
    pytest.skip("TODO")


@pytest.mark.parametrize(("max_tokens", "overlap"), [(0, 0), (10, 10), (10, 11)])
def test_invalid_limits_raise_value_error(max_tokens: int, overlap: int) -> None:
    """max_tokens < 1 or overlap >= max_tokens raises ValueError."""
    pytest.skip("TODO")


def test_abbreviations_are_not_treated_as_sentence_ends() -> None:
    """'Dr. Smith', 'e.g.' and '3.14' do not cause cuts when a better boundary exists."""
    pytest.skip("TODO")


def test_separators_are_compiled_once() -> None:
    """Patterns are compiled in __init__; split() reuses them instead of recompiling."""
    pytest.skip("TODO")
