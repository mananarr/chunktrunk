"""Document model: one loaded file = pages + ordered elements + canonical text.

Pipeline position: ``Loader -> Document -> structure stage -> ...``. The Document is
the ONLY contract between loaders and the rest of the library.

Key rule (PLAN.md D2): ``Document.text`` is the single canonical string. Every
element and every chunk stores ``char_start``/``char_end`` offsets into it, so
``doc.text[el.char_start:el.char_end] == el.text`` must always hold.

The loader therefore builds the text and the offsets together. ``assemble_text``
is the helper for that, so offsets are computed in exactly one place.
"""

from __future__ import annotations

# Sequence: accepted input type for assemble_text (any ordered collection of strings).
from collections.abc import Sequence

# dataclass/field: frozen model + a fresh dict per instance for ``metadata``.
from dataclasses import dataclass, field

# Any: metadata values are free-form JSON-like data.
from typing import Any

# Element: the Document holds an ordered tuple of them.
from chunktrunk.models.elements import Element


@dataclass(frozen=True, slots=True)
class PageInfo:
    """Per-page facts.

    Attributes:
        number: 1-based page number.
        width: Page width in PDF points.
        height: Page height in PDF points.
        is_scanned: True if the page has (almost) no text layer and needs OCR.
    """

    number: int
    width: float
    height: float
    is_scanned: bool = False

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dict."""
        # TODO: plain dict of the four fields.
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PageInfo:
        """Rebuild from ``to_dict()`` output."""
        # TODO: read the keys; is_scanned defaults to False if missing.
        raise NotImplementedError


@dataclass(frozen=True, slots=True, kw_only=True)
class Document:
    """A loaded document.

    Attributes:
        doc_id: Stable id: hash of the file bytes (same file -> same id).
        source_path: Where it was loaded from, or None for in-memory input.
        format: Short format name such as ``"pdf"``.
        title: Document title if known.
        pages: One PageInfo per page, in order.
        elements: Elements in reading order. Offsets index into ``text``.
        text: Canonical full text (elements joined with a separator).
        metadata: Free-form info: author, created date, loader name/version.
        warnings: Non-fatal problems met while loading (e.g. "page 7 unreadable").
    """

    doc_id: str
    source_path: str | None
    format: str
    title: str | None = None
    pages: tuple[PageInfo, ...] = ()
    elements: tuple[Element, ...] = ()
    text: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)
    warnings: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        """Validate that every element's offsets fit inside ``text``.

        Raises:
            ValueError: if an element span is outside ``text`` or its ``text``
                does not match ``self.text[char_start:char_end]``.
        """
        # TODO: loop over elements and check the invariant described above.
        # EDGE: decide if you also require elements to be sorted and non-overlapping.
        raise NotImplementedError

    def text_of(self, element: Element) -> str:
        """Return ``self.text[element.char_start:element.char_end]``."""
        # TODO: slice the canonical text.
        raise NotImplementedError

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-friendly dict (elements via ``Element.to_dict``)."""
        # TODO: convert nested pages/elements; tuples -> lists.
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Document:
        """Rebuild from ``to_dict()`` output (elements via ``Element.from_dict``)."""
        # TODO: reverse of to_dict; lists -> tuples.
        raise NotImplementedError


def assemble_text(
    parts: Sequence[str], separator: str = "\n\n"
) -> tuple[str, list[tuple[int, int]]]:
    """Join element texts into the canonical document text and compute their offsets.

    Args:
        parts: Text of each element, in reading order.
        separator: String inserted between consecutive parts.

    Returns:
        ``(text, spans)`` where ``spans[i] == (start, end)`` such that
        ``text[start:end] == parts[i]``.

    Edge cases:
        Empty ``parts`` -> ``("", [])``. Empty strings in ``parts`` produce empty spans.
    """
    # TODO: walk the parts, tracking a running offset; add len(separator) between parts.
    # GOTCHA: do NOT normalise/strip text after this call, or the offsets drift.
    raise NotImplementedError
