"""Section hierarchy: ``section_path`` for every element, and the Section list.

Pipeline position: after the loader (and ``detect_headings``), before the profiler.

    Document(raw elements) -> apply_structure -> Document(with headings + section_path)
    Document               -> split_into_sections -> tuple[Section, ...]

Concepts you need:
    * **Heading stack**: walk the elements in order, keeping a stack of the current
      headings. A heading of level L pops the stack down to level L-1, then pushes itself.
      The stack's texts are the ``section_path``.
    * **Skipped levels**: a level-3 heading right after a level-1 (no level 2) is legal
      in real documents; don't crash, don't invent headings.
    * **Preamble**: elements before the first heading have an empty path.

Gotchas: documents with no headings at all (one headless section), consecutive headings
with no body, heading levels that go UP by more than one.
"""

from __future__ import annotations

# dataclasses.replace: elements are frozen, so "filling" section_path means making copies.
from dataclasses import replace  # noqa: F401  # used by fill_section_paths / apply_structure

# ChunkConfig: passed through to detect_headings.
from chunktrunk.config import ChunkConfig

# Document/Element/Section: inputs and outputs.
from chunktrunk.models.document import Document
from chunktrunk.models.elements import Element
from chunktrunk.models.section import Section

# detect_headings: step 1 of apply_structure.
from chunktrunk.structure.headings import detect_headings  # noqa: F401  # used by apply_structure


def fill_section_paths(elements: tuple[Element, ...]) -> tuple[Element, ...]:
    """Return copies of ``elements`` with ``section_path`` set.

    A Heading's own path INCLUDES itself (so a chunk made only of a heading still has a path).

    Returns:
        New tuple, same order and length.
    """
    # TODO: maintain the heading stack described in the module docstring.
    raise NotImplementedError


def apply_structure(doc: Document, config: ChunkConfig) -> Document:
    """Run heading detection and path filling; return a new Document.

    Offsets and ``text`` are untouched; only element classes/paths change.
    """
    # TODO: detect_headings -> fill_section_paths -> dataclasses.replace(doc, elements=...).
    raise NotImplementedError


def split_into_sections(doc: Document) -> tuple[Section, ...]:
    """Cut the document into flat sections, one per heading (plus a preamble if any).

    Rules:
        * A heading starts a new section; the section runs until the next heading.
        * Content before the first heading becomes a section with ``heading=None``, ``level=0``.
        * A document with no headings yields exactly one headless section.
        * ``section_id`` values are stable and unique (e.g. ``"s000"``, ``"s001"``).

    Raises:
        ValueError: if ``doc`` has no elements (decide: or return an empty tuple).
    """
    # TODO: single pass; start a new section whenever a Heading is seen.
    raise NotImplementedError
