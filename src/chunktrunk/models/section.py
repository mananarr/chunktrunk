"""Section model: a heading plus the elements that belong to it.

Pipeline position: produced by ``structure.hierarchy.split_into_sections`` and
consumed by the profiler, router and strategies. Routing and chunking work
PER SECTION, so this is the unit most of the pipeline passes around.

Design choice (flat sections): each heading starts a new section that runs until
the next heading of ANY level. Nesting is expressed through ``path`` and ``level``
rather than a tree, which keeps strategies simple.
"""

from __future__ import annotations

# dataclass: plain frozen data holder.
from dataclasses import dataclass

# Element/Heading: a section holds elements and (optionally) its heading.
from chunktrunk.models.elements import Element, Heading


@dataclass(frozen=True, slots=True, kw_only=True)
class Section:
    """A contiguous run of elements under one heading.

    Attributes:
        section_id: Unique within the document (e.g. ``"s003"``).
        heading: The heading that opens the section, or None for content before
            the first heading (the "preamble") or for documents with no headings.
        path: Heading texts from the root down to this section (same as the
            ``section_path`` of its elements).
        level: Heading level (1 = top). 0 for a preamble / headless section.
        elements: All elements of the section in reading order. If ``heading`` is
            set it is the FIRST element, so concatenating the elements covers the
            full section text.
        char_start: Offset of the first element in ``Document.text``.
        char_end: Offset just past the last element in ``Document.text``.
    """

    section_id: str
    heading: Heading | None
    path: tuple[str, ...]
    level: int
    elements: tuple[Element, ...]
    char_start: int
    char_end: int
