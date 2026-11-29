"""Profiler: compute cheap signals from a Document and its Sections.

Pipeline position: ``Document + Sections -> profile_document -> DocumentProfile``,
read by the router. It must be CHEAP: no chunking, no model calls; one pass over the text.

Concepts: token counts per element (use the shared tokenizer, built once), paragraph
length statistics, heading coverage (tokens under a real heading / all tokens).

Gotchas: empty sections, documents with zero headings (coverage 0.0, depth 0), division
by zero in ratios, counting tokens of the same text twice (cache per element if needed).
"""

from __future__ import annotations

# Document/Section: inputs.
from chunktrunk.models.document import Document
from chunktrunk.models.section import Section

# Profile classes: outputs.
from chunktrunk.profiling.signals import DocumentProfile, SectionProfile

# Tokenizer: measures token counts.
from chunktrunk.tokenizers.base import Tokenizer


def profile_section(section: Section, tokenizer: Tokenizer) -> SectionProfile:
    """Compute signals for one section.

    Returns:
        SectionProfile with table/code/scanned signals left at 0.0.
    """
    # TODO: iterate section.elements; count tokens; track paragraph stats.
    raise NotImplementedError


def profile_document(
    doc: Document, sections: tuple[Section, ...], tokenizer: Tokenizer
) -> DocumentProfile:
    """Compute document-level signals plus a SectionProfile per section.

    Edge cases:
        No sections -> zeros everywhere; no headings -> ``heading_depth=0``,
        ``heading_coverage=0.0``.
    """
    # TODO: call profile_section for each section, then aggregate.
    raise NotImplementedError
