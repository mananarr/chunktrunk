"""Profile data classes: the signals the router reads.

Pipeline position: ``Profiler -> SectionProfile / DocumentProfile -> Router``.

Signals for table/code/scanned content exist from day one with value 0.0 so later phases
fill in values without changing the plumbing (PLAN.md section 3, Phase A note).
"""

from __future__ import annotations

# dataclass: plain frozen signal holders.
from dataclasses import dataclass

# Any: to_dict return type.
from typing import Any


@dataclass(frozen=True, slots=True, kw_only=True)
class SectionProfile:
    """Signals for one section.

    Attributes:
        section_id: Id of the profiled Section.
        level: Heading level (0 = headless).
        n_elements: Number of elements.
        n_tokens: Total tokens in the section.
        n_paragraphs: Number of paragraph elements.
        avg_paragraph_tokens: Mean paragraph length in tokens (0.0 if none).
        max_paragraph_tokens: Longest paragraph in tokens.
        has_heading: True if the section is opened by a heading.
        table_ratio: Share of tokens in tables (0.0 until tables are supported).
        code_density: Share of tokens in code (0.0 until supported).
        scanned_ratio: Share of pages that are scanned (0.0 until OCR is supported).
    """

    section_id: str
    level: int
    n_elements: int
    n_tokens: int
    n_paragraphs: int
    avg_paragraph_tokens: float
    max_paragraph_tokens: int
    has_heading: bool
    table_ratio: float = 0.0
    code_density: float = 0.0
    scanned_ratio: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dict."""
        # TODO: plain dict of the fields.
        raise NotImplementedError


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentProfile:
    """Signals for the whole document.

    Attributes:
        n_pages: Page count.
        n_sections: Section count.
        n_tokens: Total tokens.
        heading_depth: Deepest heading level present (0 if no headings).
        heading_coverage: Share of tokens that sit under a real heading (0.0-1.0).
        inferred_heading_ratio: Share of headings that were inferred rather than native.
        avg_paragraph_tokens: Mean paragraph length across the document.
        table_ratio: See SectionProfile (0.0 for now).
        code_density: See SectionProfile (0.0 for now).
        scanned_ratio: See SectionProfile (0.0 for now).
        sections: Per-section profiles, in document order.
    """

    n_pages: int
    n_sections: int
    n_tokens: int
    heading_depth: int
    heading_coverage: float
    inferred_heading_ratio: float
    avg_paragraph_tokens: float
    table_ratio: float = 0.0
    code_density: float = 0.0
    scanned_ratio: float = 0.0
    sections: tuple[SectionProfile, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dict (sections via ``SectionProfile.to_dict``)."""
        # TODO: nested dicts; tuples -> lists.
        raise NotImplementedError
