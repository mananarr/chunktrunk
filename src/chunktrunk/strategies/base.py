"""Strategy base class and registry.

Pipeline position: the router picks a strategy NAME per section; the pipeline looks it up
here, builds it once, and calls ``chunk(section, doc)``.

Contract (PLAN.md D8): reusable state (tokenizer, splitter, compiled regexes) is built in
``__init__`` once and reused for every section; ``chunk`` is then cheap and side-effect free.
Chunks must be deterministic: same section + config -> identical chunks, ids and hashes.
"""

from __future__ import annotations

# ABC/abstractmethod: strategies share helpers, so a base class fits better than a Protocol.
from abc import ABC, abstractmethod

# ClassVar: per-class constants (name, structure flag).
from typing import ClassVar

# ChunkConfig: sizes and overlap come from here.
from chunktrunk.config import ChunkConfig

# Chunk/Document/Section: what strategies consume and produce.
from chunktrunk.models.chunk import Chunk
from chunktrunk.models.document import Document
from chunktrunk.models.elements import Element
from chunktrunk.models.section import Section

# TextSplitter/Tokenizer: injected dependencies.
from chunktrunk.splitters.base import TextSplitter
from chunktrunk.tokenizers.base import Tokenizer

# Registry filled by register_strategy (name -> class).
_STRATEGIES: dict[str, type[Strategy]] = {}


class Strategy(ABC):
    """Base class for all chunking strategies.

    Attributes:
        name: Registry name, e.g. ``"recursive"``. Must be unique.
        is_structure_based: True if the strategy follows document structure
            (default overlap 0), False for size-driven ones (default overlap 10-15%).
    """

    name: ClassVar[str]
    is_structure_based: ClassVar[bool] = False

    def __init__(self, config: ChunkConfig, tokenizer: Tokenizer, splitter: TextSplitter) -> None:
        """Store dependencies and precompute anything reusable (chunk size, overlap)."""
        # TODO: keep config/tokenizer/splitter; compute chunk size + overlap once here.
        raise NotImplementedError

    @abstractmethod
    def chunk(self, section: Section, doc: Document) -> list[Chunk]:
        """Chunk one section.

        Args:
            section: The section to chunk.
            doc: The owning document (``doc.text`` is the source for offsets).

        Returns:
            Chunks in reading order. Empty section -> empty list.
        """

    def _build_chunk(
        self,
        doc: Document,
        char_start: int,
        char_end: int,
        elements: tuple[Element, ...],
        section: Section,
    ) -> Chunk:
        """Create a fully populated Chunk for ``doc.text[char_start:char_end]``.

        Fills: text, token_count, doc_id, pages, offsets, dominant element type,
        element_ids, section_path, strategy name/params, chunk_id, content_hash.
        Shared by all strategies so metadata is built in exactly one place.
        """
        # TODO: use make_chunk_id / compute_content_hash from models.chunk.
        # EDGE: dominant element type when a chunk mixes types; page range from elements.
        raise NotImplementedError


def register_strategy(cls: type[Strategy]) -> type[Strategy]:
    """Class decorator that adds a strategy to the registry under ``cls.name``.

    Raises:
        ValueError: on duplicate names.
    """
    # TODO: check duplicates, store, return cls unchanged.
    raise NotImplementedError


def get_strategy_class(name: str) -> type[Strategy]:
    """Return the strategy class registered as ``name``.

    Raises:
        KeyError: if unknown; the message should list the available names.
    """
    # TODO: lookup + helpful error.
    raise NotImplementedError


def available_strategies() -> list[str]:
    """Return registered strategy names, sorted."""
    # TODO: sorted(_STRATEGIES).
    raise NotImplementedError
