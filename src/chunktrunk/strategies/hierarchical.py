"""Hierarchical (structure-based) strategy: respect element boundaries inside a section.

Pipeline position: chosen by the router for sections with clear heading structure.

Concepts:
    * A section that fits the size limit becomes ONE chunk (heading + body together,
      so the heading is never an orphan).
    * A larger section is packed greedily from whole elements (paragraphs) up to the
      limit; chunk borders fall BETWEEN elements.
    * A single element bigger than the limit is split with the splitter.
    * Overlap is 0 (structure-based default).

Gotchas: orphan headings (a heading alone at the end of a chunk: attach it to the next
chunk), tiny trailing chunks (merge when < ``min_chunk_tokens``), page range of a
chunk that spans a page break, and which ``element_type`` to report for mixed chunks.
"""

from __future__ import annotations

# Chunk/Document/Section: signature types.
from chunktrunk.models.chunk import Chunk
from chunktrunk.models.document import Document
from chunktrunk.models.section import Section

# Strategy/register_strategy: base class and registration decorator.
from chunktrunk.strategies.base import Strategy, register_strategy


@register_strategy
class HierarchicalStrategy(Strategy):
    """Pack whole elements into chunks, keeping headings attached to their content."""

    name = "hierarchical"
    is_structure_based = True

    def chunk(self, section: Section, doc: Document) -> list[Chunk]:
        """Chunk one section along its element boundaries."""
        # TODO: greedy loop over section.elements with a running token count.
        # HINT: the chunk text is a slice of doc.text from the first to the last packed
        # element, so offsets round-trip.
        raise NotImplementedError
