"""Test skeletons for chunktrunk.loaders.pdf. Write the bodies yourself."""

from pathlib import Path

import pytest


def test_can_load_pdf_extension_only() -> None:
    """can_load is True for .pdf/.PDF and False for .docx."""
    pytest.skip("TODO")


def test_load_returns_document_with_pages(simple_report_pdf: Path) -> None:
    """Loading the report gives a Document with the right page count and PageInfo sizes."""
    pytest.skip("TODO")


def test_element_offsets_round_trip(simple_report_pdf: Path) -> None:
    """For every element, doc.text[char_start:char_end] == element.text."""
    pytest.skip("TODO")


def test_elements_are_in_reading_order(simple_report_pdf: Path) -> None:
    """Offsets are strictly non-decreasing and pages never go backward."""
    pytest.skip("TODO")


def test_bbox_uses_top_left_origin(simple_report_pdf: Path) -> None:
    """The first element on page 1 has a small y0 (near the top), not a large one."""
    pytest.skip("TODO")


def test_layout_font_sizes_are_captured(simple_report_pdf: Path) -> None:
    """Heading-like lines have a larger layout.font_size than body paragraphs."""
    pytest.skip("TODO")


def test_doc_id_is_stable_for_same_file(simple_report_pdf: Path) -> None:
    """Loading twice gives identical doc_id; a different file gives a different one."""
    pytest.skip("TODO")


def test_line_break_hyphenation_is_handled(numbered_paper_pdf: Path) -> None:
    """Soft line breaks inside a paragraph become single spaces (no '\\n' mid-sentence)."""
    pytest.skip("TODO")


def test_blank_page_adds_warning_not_error() -> None:
    """A PDF with an empty page loads; PageInfo.is_scanned is True and a warning is recorded."""
    pytest.skip("TODO")


def test_missing_file_raises_loader_error(tmp_path: Path) -> None:
    """A nonexistent path raises LoaderError (or FileNotFoundError; decide and document)."""
    pytest.skip("TODO")


def test_corrupt_file_raises_loader_error(tmp_path: Path) -> None:
    """A file with a .pdf extension but garbage bytes raises LoaderError."""
    pytest.skip("TODO")
