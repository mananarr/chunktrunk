"""Test skeletons for chunktrunk.models.document. Write the bodies yourself."""

import pytest


def test_assemble_text_empty_input() -> None:
    """assemble_text([]) returns ('', [])."""
    pytest.skip("TODO")


def test_assemble_text_spans_slice_back_to_parts() -> None:
    """For every i, text[start:end] == parts[i]."""
    pytest.skip("TODO")


def test_assemble_text_custom_separator() -> None:
    """A custom separator is used between parts and offsets account for its length."""
    pytest.skip("TODO")


def test_assemble_text_empty_part_gives_empty_span() -> None:
    """An empty string part yields start == end and keeps later offsets correct."""
    pytest.skip("TODO")


def test_document_rejects_element_outside_text() -> None:
    """An element whose span exceeds len(text) raises ValueError."""
    pytest.skip("TODO")


def test_document_rejects_element_text_mismatch() -> None:
    """element.text != text[char_start:char_end] raises ValueError."""
    pytest.skip("TODO")


def test_document_text_of_returns_slice() -> None:
    """doc.text_of(element) equals element.text for valid documents."""
    pytest.skip("TODO")


def test_document_dict_round_trip() -> None:
    """Document.from_dict(d.to_dict()) == d, with pages, elements and metadata."""
    pytest.skip("TODO")


def test_pageinfo_dict_round_trip() -> None:
    """PageInfo survives to_dict/from_dict; is_scanned defaults to False when missing."""
    pytest.skip("TODO")
