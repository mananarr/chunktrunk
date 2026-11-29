"""Test skeletons for chunktrunk.structure.headings. Write the bodies yourself."""

import pytest


def test_body_font_size_is_weighted_by_text_length() -> None:
    """A few long body paragraphs outweigh many short large-font lines."""
    pytest.skip("TODO")


def test_body_font_size_default_without_layout() -> None:
    """Elements with no LayoutInfo give the documented default size."""
    pytest.skip("TODO")


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("1. Introduction", ("1", 1)),
        ("2.1 Methods", ("2.1", 2)),
        ("3.4.5 Details", ("3.4.5", 3)),
        ("2023 was a good year", None),
        ("3 apples fell", None),
    ],
)
def test_parse_numbering(text: str, expected: tuple[str, int] | None) -> None:
    """parse_numbering recognises section numbers and rejects look-alikes."""
    pytest.skip("TODO")


def test_large_bold_short_line_is_candidate() -> None:
    """A short, bold, larger-than-body line is a heading candidate."""
    pytest.skip("TODO")


def test_long_sentence_with_period_is_not_candidate() -> None:
    """A long paragraph ending with a period is not a candidate even if bold."""
    pytest.skip("TODO")


def test_levels_follow_font_size_rank() -> None:
    """Bigger heading font sizes get lower level numbers (level 1 = biggest)."""
    pytest.skip("TODO")


def test_levels_follow_numbering_depth() -> None:
    """'2.1' gets level 2 and '2.1.1' level 3, regardless of font size."""
    pytest.skip("TODO")


def test_levels_are_capped_at_max_heading_level() -> None:
    """Deeper numbering never exceeds config.max_heading_level."""
    pytest.skip("TODO")


def test_native_headings_are_preserved() -> None:
    """Existing Heading elements (source='native') are returned unchanged."""
    pytest.skip("TODO")


def test_detect_headings_keeps_offsets_and_length() -> None:
    """Output has the same length/order and identical char offsets as the input."""
    pytest.skip("TODO")


def test_inferred_headings_are_marked_inferred() -> None:
    """Promoted headings have source == 'inferred'."""
    pytest.skip("TODO")


def test_repeated_page_header_is_not_a_heading() -> None:
    """A line repeated on every page (running header) is not promoted."""
    pytest.skip("TODO")


def test_document_without_candidates_is_unchanged() -> None:
    """Plain body text produces no headings."""
    pytest.skip("TODO")
