"""Fixed-size strategy: windows of N tokens with overlap, cut at word boundaries.

Pipeline position: the fallback for text with no usable structure (no headings, messy
layout). Simple and predictable, which is why it is the baseline other strategies are
compared against.

Concepts: fixed size with ~10-15% overlap (set by ChunkConfig); boundaries searched
BACKWARD from the limit, but only down to whitespace (no sentence/paragraph ladder:
that's what ``recursive`` adds).

Gotchas: overlap must not duplicate a whole short chunk; the last chunk can be tiny
(merge it with the previous when under ``min_chunk_tokens``); chunks never cross section
borders because the strategy sees one section at a time.
"""

from __future__ import annotations

# Chunk/Document/Section: signature types.
from chunktrunk.models.chunk import Chunk
from chunktrunk.models.document import Document
from chunktrunk.models.section import Section

# Strategy/register_strategy: base class and registration decorator.
from chunktrunk.strategies.base import Strategy, register_strategy


@register_strategy
class FixedStrategy(Strategy):
    """Fixed token windows with overlap, cut at whitespace."""

    name = "fixed"
    is_structure_based = False

    def chunk(self, section: Section, doc: Document) -> list[Chunk]:
        """Split the section text into fixed-size, overlapping chunks."""
        # TODO: take doc.text[section.char_start:section.char_end]; ask the splitter for
        # spans (offsets are relative to that slice: add section.char_start!); build chunks.
        # HINT: overlapping chunks make char offsets overlap; that's expected.
        raise NotImplementedError
