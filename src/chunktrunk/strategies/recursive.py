"""Recursive strategy: split on the strongest separator that keeps chunks under the limit.

Pipeline position: the general-purpose choice for prose with long paragraphs but weak
heading structure.

Concepts: try paragraph breaks first; any piece still over the limit is split by the
next separator (line, sentence, whitespace), recursively. Small neighbouring pieces are
merged back up to the limit so chunks are not tiny. Overlap ~10-15% (config default).

Gotchas: merging must not cross the section border; pieces that are individually
over the limit even after the last separator need a hard cut; keep offsets exact while
merging (a merged chunk spans from the first piece's start to the last piece's end).
"""

from __future__ import annotations

# Chunk/Document/Section: signature types.
from chunktrunk.models.chunk import Chunk
from chunktrunk.models.document import Document
from chunktrunk.models.section import Section

# Strategy/register_strategy: base class and registration decorator.
from chunktrunk.strategies.base import Strategy, register_strategy


@register_strategy
class RecursiveStrategy(Strategy):
    """Separator-ladder splitting with greedy merging of small pieces."""

    name = "recursive"
    is_structure_based = False

    def chunk(self, section: Section, doc: Document) -> list[Chunk]:
        """Split the section text recursively, then merge small pieces up to the size limit."""
        # TODO: splitter.split gives the size-limited spans; decide how recursion and the
        # splitter's separator ladder divide the work (the ladder may already be recursive).
        raise NotImplementedError
