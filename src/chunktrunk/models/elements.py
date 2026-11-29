"""Typed document elements: the building blocks a loader produces.

Pipeline position: ``Loader -> [Element, ...] -> Document``. Loaders turn a file
into an ordered list of elements (heading, paragraph, table, ...). Every later
stage (structure, profiler, router, strategies, evaluator) reads these classes
and never touches the original file format.

Design rules (see PLAN.md, decisions D1-D3):
    * Plain frozen dataclasses: no logic beyond validation and (de)serialization.
    * ``char_start`` / ``char_end`` point into the canonical ``Document.text``.
    * Bounding boxes are normalised by the loader: PDF points, origin top-left.
    * Pages are 1-based (matches what a human sees in a PDF viewer).
    * Because elements are frozen, later stages (e.g. structure filling in
      ``section_path``) produce *new* elements with ``dataclasses.replace``.
"""

from __future__ import annotations

# dataclass: the model base. field is only needed if we want mutable defaults
# or per-field options (we use tuples, so probably not).
from dataclasses import dataclass

# Enum: a closed set of element kinds, serialised by value in to_dict().
from enum import Enum

# Any / ClassVar / Literal: typing for the free-form dict form, the per-class
# constant element_type, and the closed set of heading sources.
from typing import Any, ClassVar, Literal


class ElementType(str, Enum):
    """Closed set of element kinds. Values are the strings used in JSON."""

    HEADING = "heading"
    PARAGRAPH = "paragraph"
    LIST = "list"
    TABLE = "table"
    IMAGE = "image"
    CODE = "code"
    KEY_VALUE = "key_value"


@dataclass(frozen=True, slots=True)
class BBox:
    """Axis-aligned bounding box on one page.

    Coordinates are PDF points (1/72 inch) with the origin at the TOP-LEFT of the
    page, y growing downward. pdfminer/pdfplumber use a bottom-left origin in
    some APIs, so the loader must convert once, at the boundary.

    Attributes:
        page: 1-based page number this box lives on.
        x0: Left edge.
        y0: Top edge.
        x1: Right edge.
        y1: Bottom edge.
    """

    page: int
    x0: float
    y0: float
    x1: float
    y1: float

    def __post_init__(self) -> None:
        """Validate the box.

        Raises:
            ValueError: if ``page < 1``, ``x0 > x1`` or ``y0 > y1``.
        """
        # TODO: check the three conditions above and raise ValueError with a clear message.
        # HINT: frozen dataclasses cannot assign in __post_init__, but validation only reads.
        raise NotImplementedError

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dict."""
        # TODO: build a plain dict of the five fields.
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BBox:
        """Rebuild a BBox from ``to_dict()`` output.

        Raises:
            KeyError: if a required key is missing.
        """
        # TODO: read the five keys and construct the object.
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class LayoutInfo:
    """Raw visual signals for an element, used by structure/profiler only.

    Chunkers must not depend on these. They exist so heading detection and
    profiling can run after loading without re-opening the file.

    Attributes:
        font_size: Dominant font size in points, or None if unknown.
        font_name: Dominant font name, or None.
        is_bold: True if most characters are bold.
        is_italic: True if most characters are italic.
        indent: Left indent in points relative to the page's text margin, or None.
    """

    font_size: float | None = None
    font_name: str | None = None
    is_bold: bool = False
    is_italic: bool = False
    indent: float | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dict."""
        # TODO: plain dict of the five fields.
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> LayoutInfo:
        """Rebuild from ``to_dict()`` output; missing keys fall back to defaults."""
        # TODO: use dict.get with the field defaults.
        raise NotImplementedError


# kw_only=True on every element dataclass: subclasses add required fields, and without
# kw_only a required field cannot follow a field that has a default (TypeError).
@dataclass(frozen=True, slots=True, kw_only=True)
class Element:
    """Base class for all elements. Do not instantiate directly.

    Attributes:
        element_id: Unique within the document (e.g. ``"e0042"``). Stable for the same input.
        text: The element's text exactly as stored in ``Document.text[char_start:char_end]``.
        page_start: First page (1-based) the element appears on.
        page_end: Last page (>= page_start); differs for elements crossing a page break.
        char_start: Start offset into ``Document.text`` (inclusive).
        char_end: End offset into ``Document.text`` (exclusive).
        bbox: One BBox per page the element touches; empty if unknown.
        section_path: Headings from the document root down to this element's section.
            Empty until the structure stage fills it in.
        layout: Raw layout signals, if the loader provided them.
    """

    # Set by each subclass. ClassVar means "not a dataclass field".
    element_type: ClassVar[ElementType]

    element_id: str
    text: str
    page_start: int
    page_end: int
    char_start: int
    char_end: int
    bbox: tuple[BBox, ...] = ()
    section_path: tuple[str, ...] = ()
    layout: LayoutInfo | None = None

    def __post_init__(self) -> None:
        """Validate common invariants.

        Raises:
            ValueError: if ``page_start < 1``, ``page_end < page_start`` or
                ``char_end < char_start``.
        """
        # TODO: check the invariants above.
        # EDGE: char_start == char_end (empty element) - decide whether to allow it and document.
        raise NotImplementedError

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-friendly dict including a ``"type"`` key.

        Subclasses add their own fields on top of the common ones.
        """
        # TODO: common fields + {"type": self.element_type.value}; nested objects via their to_dict.
        # HINT: tuples -> lists; subclasses can call a shared helper and extend the result.
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Element:
        """Rebuild the correct subclass from ``to_dict()`` output.

        Raises:
            ValueError: if ``data["type"]`` is unknown.
        """
        # TODO: look up the subclass from data["type"], then build it.
        # HINT: a module-level dict {ElementType: class} is the simplest dispatch table.
        # GOTCHA: JSON gives lists; fields are typed as tuples, so convert back.
        raise NotImplementedError


@dataclass(frozen=True, slots=True, kw_only=True)
class Heading(Element):
    """A section title.

    Attributes:
        level: 1 = top level. Always >= 1.
        numbering: Leading number label such as ``"2.1"``, if present.
        source: ``"native"`` if the file declared it (outline/style), ``"inferred"`` if the
            structure stage guessed it from font size/numbering/bold.
    """

    element_type: ClassVar[ElementType] = ElementType.HEADING

    level: int
    numbering: str | None = None
    source: Literal["native", "inferred"] = "native"


@dataclass(frozen=True, slots=True, kw_only=True)
class Paragraph(Element):
    """A block of running text. No extra fields."""

    element_type: ClassVar[ElementType] = ElementType.PARAGRAPH


@dataclass(frozen=True, slots=True, kw_only=True)
class ListElement(Element):
    """A bulleted or numbered list.

    Named ``ListElement`` to avoid shadowing ``typing.List`` / confusing with ``list``.

    Attributes:
        items: Item texts in order, without bullet/number markers.
        ordered: True for numbered lists.
    """

    element_type: ClassVar[ElementType] = ElementType.LIST

    items: tuple[str, ...] = ()
    ordered: bool = False


@dataclass(frozen=True, slots=True, kw_only=True)
class Table(Element):
    """A table (special chunking arrives in a later phase; the model exists now).

    Attributes:
        rows: Cell texts, row-major. Row length may vary for merged cells.
        header_rows: How many leading rows are header rows (0 if none detected).
        caption: Caption text if found.
    """

    element_type: ClassVar[ElementType] = ElementType.TABLE

    rows: tuple[tuple[str, ...], ...] = ()
    header_rows: int = 0
    caption: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Image(Element):
    """An image or figure (later phase; the model exists now).

    Attributes:
        caption: Caption text if found.
        ocr_text: Text recognised inside the image, if OCR ran.
        vlm_description: Optional model-generated description.
        image_ref: Opaque reference to the image data (path/key), not the bytes.
    """

    element_type: ClassVar[ElementType] = ElementType.IMAGE

    caption: str | None = None
    ocr_text: str | None = None
    vlm_description: str | None = None
    image_ref: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Code(Element):
    """A code block (later phase).

    Attributes:
        language: Declared or guessed language name, or None.
    """

    element_type: ClassVar[ElementType] = ElementType.CODE

    language: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class KeyValue(Element):
    """Form-style data such as invoice fields (later phase).

    Attributes:
        pairs: ``(key, value)`` tuples in reading order.
    """

    element_type: ClassVar[ElementType] = ElementType.KEY_VALUE

    pairs: tuple[tuple[str, str], ...] = ()
