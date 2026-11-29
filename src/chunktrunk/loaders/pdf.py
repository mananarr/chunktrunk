"""PDF loader for digital (text-layer) PDFs, built on pdfplumber.

Pipeline position: ``file.pdf -> PdfLoader.load -> Document``.

Concepts you need:
    * **Characters, not paragraphs**: pdfplumber exposes individual characters
      (``page.chars``) with ``text``, ``size``, ``fontname`` and a bounding box.
      Words, lines and paragraphs must be rebuilt from them.
    * **Coordinates**: pdfplumber gives ``x0, x1, top, bottom`` measured from the
      TOP-left (convenient) but also ``y0, y1`` measured from the BOTTOM. Pick one
      convention and convert once. Our convention: points, origin top-left (D3).
    * **Font signals**: most-common font size = body text. Larger/bold lines are
      heading candidates (used later by the structure stage, so keep them in
      ``LayoutInfo``).
    * **Reading order**: single-column assumed for v0.1.0. Multi-column is a known
      limitation, documented in README.
    * **Scanned pages**: a page with (almost) no characters has no text layer.
      Flag it (``PageInfo.is_scanned``); OCR comes in a later phase.

Gotchas: hyphenation at line ends, ligatures (``ﬁ``), repeated headers/footers on
every page, empty pages, encrypted PDFs, pdfminer warnings for broken fonts.

Optional extras: none needed here; pdfplumber is a core dependency.
"""

from __future__ import annotations

# hashlib: doc_id = hash of file bytes.
import hashlib  # noqa: F401  # used by _compute_doc_id

# dataclass: tiny internal record types for lines/blocks.
from dataclasses import dataclass

# Path: input type.
from pathlib import Path

# Any: pdfplumber has no type stubs (mypy override in pyproject), so pages are typed Any.
from typing import Any

# Loader-related types: LoaderError is raised for unreadable files.
from chunktrunk.loaders.base import LoaderError  # noqa: F401  # raised in load()

# Document model pieces the loader assembles.
from chunktrunk.models.document import Document, PageInfo  # noqa: F401  # built in load()
from chunktrunk.models.elements import BBox, Element, LayoutInfo  # noqa: F401  # built in load()


@dataclass(frozen=True, slots=True)
class RawLine:
    """One visual line of text on a page, before it becomes an element.

    Attributes:
        page: 1-based page number.
        text: Line text.
        x0: Left edge (points, top-left origin).
        y0: Top edge.
        x1: Right edge.
        y1: Bottom edge.
        font_size: Dominant font size in the line.
        font_name: Dominant font name.
        is_bold: True if most characters are bold.
    """

    page: int
    text: str
    x0: float
    y0: float
    x1: float
    y1: float
    font_size: float
    font_name: str
    is_bold: bool


@dataclass(frozen=True, slots=True)
class RawBlock:
    """Consecutive lines that belong together (a future paragraph or heading).

    Attributes:
        lines: The lines in reading order.
    """

    lines: tuple[RawLine, ...]


class PdfLoader:
    """Loads digital PDFs into a Document of Heading-candidate/Paragraph elements."""

    name = "pdf"
    extensions = (".pdf",)

    def can_load(self, path: Path) -> bool:
        """Return True for ``.pdf`` files (case-insensitive)."""
        # TODO: compare path.suffix.lower() with self.extensions.
        raise NotImplementedError

    def load(self, path: Path) -> Document:
        """Read a PDF and return a Document.

        Steps:
            1. Open with pdfplumber (wrap failures in LoaderError).
            2. For each page: build PageInfo, extract RawLines, group into RawBlocks.
               A page that raises -> warning + continue (PLAN.md D15).
            3. Turn blocks into elements (Paragraph; the structure stage promotes
               headings, unless the PDF has a native outline you choose to use).
            4. ``assemble_text`` for canonical text + offsets, then build elements
               WITH offsets, then the Document.

        Raises:
            LoaderError: if the file is missing, corrupt or encrypted.
        """
        # TODO: implement the steps above using the helpers below.
        raise NotImplementedError

    def _compute_doc_id(self, path: Path) -> str:
        """Return a stable id: hex digest of the file bytes (same file -> same id)."""
        # HINT: read in chunks (not all at once) so big files don't blow up memory.
        raise NotImplementedError

    def _extract_lines(self, page: Any, page_number: int) -> list[RawLine]:
        """Rebuild text lines (with font info and bbox) from a pdfplumber page.

        Args:
            page: A ``pdfplumber.page.Page``.
            page_number: 1-based page number to stamp on each line.

        Returns:
            Lines in reading order (top to bottom, left to right).
        """
        # HINT: pdfplumber's extract_words(extra_attrs=["size", "fontname"]) gets you
        # most of the way; group words whose ``top`` is within a small tolerance.
        # GOTCHA: bold is usually only visible in the font NAME ("Arial-BoldMT").
        raise NotImplementedError

    def _group_lines_into_blocks(self, lines: list[RawLine]) -> list[RawBlock]:
        """Group consecutive lines into blocks (future paragraphs).

        Heuristics to consider: vertical gap larger than normal line spacing starts a
        new block; a font-size change starts a new block; a new bullet/number starts one.
        """
        # TODO: implement a single pass over ``lines`` comparing neighbours.
        raise NotImplementedError

    def _is_scanned_page(self, page: Any) -> bool:
        """Return True if the page has too little text to be a digital page."""
        # HINT: count chars vs. a small threshold; also check whether images cover the page.
        raise NotImplementedError

    def _block_to_layout(self, block: RawBlock) -> LayoutInfo:
        """Summarise a block's font signals (dominant size, bold, indent) as LayoutInfo."""
        # HINT: weight by number of characters, not by number of lines.
        raise NotImplementedError

    def _block_text(self, block: RawBlock) -> str:
        """Join a block's lines into one text string.

        EDGE: de-hyphenate a word split across two lines only when safe; collapse the
        line breaks inside a paragraph to single spaces.
        """
        # GOTCHA: do this BEFORE offsets are computed. Never alter text afterwards.
        raise NotImplementedError
