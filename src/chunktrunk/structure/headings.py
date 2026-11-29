"""Heading detection from layout signals (font size, numbering, bold).

Pipeline position: ``Document.elements`` (all Paragraphs) -> ``detect_headings`` ->
elements where some Paragraphs became ``Heading`` with a ``level``. Used when the file
has no usable outline/TOC; the idea is inspired by IBM STAIR (rebuild a TOC from layout).

Concepts you need:
    * **Body font size**: the most common size (weighted by text length) is "normal".
    * **Candidate heading**: short, not ending in a sentence period, and (larger than
      body OR bold OR numbered).
    * **Level assignment**: rank the distinct heading font sizes (bigger = higher level),
      or use numbering depth ("2.1.3" -> level 3). Numbering is the stronger signal.

Gotchas: running headers/footers repeat on every page and look like headings; table
captions; bold lead-in sentences; all-caps body text; numbered lists vs numbered headings.
"""

from __future__ import annotations

# re: numbering patterns ("1.", "2.1", "A.", "Chapter 3") compiled once at module level.
import re  # noqa: F401  # numbering regex

# ChunkConfig: thresholds (heading_size_ratio, max_heading_level).
from chunktrunk.config import ChunkConfig

# Element/Heading: input/output element types.
from chunktrunk.models.elements import Element, Heading  # noqa: F401  # Heading built in detect_headings


def body_font_size(elements: tuple[Element, ...]) -> float:
    """Return the dominant ("body") font size, weighted by text length.

    Returns:
        The size in points; a sensible default (e.g. 11.0) if no element has layout info.
    """
    # HINT: collections.Counter keyed by rounded size, weighted by len(element.text).
    raise NotImplementedError


def parse_numbering(text: str) -> tuple[str, int] | None:
    """Detect a leading section number in ``text``.

    Returns:
        ``(label, depth)`` e.g. ``("2.1", 2)`` for "2.1 Methods", or None if absent.

    Edge cases:
        "1." alone, "1.2.3", "Chapter 4", "A.1", "IV." and false positives like
        "2023 was a good year" or "3 apples".
    """
    # TODO: one precompiled regex + a small interpretation step.
    raise NotImplementedError


def is_heading_candidate(element: Element, body_size: float, config: ChunkConfig) -> bool:
    """Decide whether a Paragraph looks like a heading.

    Combine: short length, no terminal period (or numbered), and
    size >= ``body_size * config.heading_size_ratio`` or bold or numbered.
    """
    # TODO: implement with the signals listed in the module docstring.
    raise NotImplementedError


def assign_levels(candidates: list[Element], config: ChunkConfig) -> dict[str, int]:
    """Map candidate ``element_id`` -> heading level (1 = top).

    Strategy: numbering depth when present, otherwise rank by distinct font size.
    Levels are capped at ``config.max_heading_level``.
    """
    # HINT: sort distinct sizes descending; index in that list + 1 = level.
    raise NotImplementedError


def detect_headings(elements: tuple[Element, ...], config: ChunkConfig) -> tuple[Element, ...]:
    """Promote heading-like Paragraphs to ``Heading`` elements.

    Elements that are already Headings (``source="native"``) are kept as they are.
    New headings get ``source="inferred"``. Offsets, pages, bbox and layout carry over.

    Returns:
        A new tuple of the same length and order (offsets unchanged).
    """
    # TODO: body_font_size -> is_heading_candidate -> assign_levels -> build Heading objects.
    # HINT: elements are frozen; construct a new Heading from the Paragraph's fields.
    raise NotImplementedError
