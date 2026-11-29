"""Chunk model: the library's output unit, plus id/hash helpers.

Pipeline position: strategies produce Chunks; the evaluator and the user consume them.

Every Chunk carries enough metadata to trace it back to the source (doc id, pages,
char offsets, element ids, section_path) and to reproduce it (strategy, content hash).
Ids and hashes are deterministic (PLAN.md D10): same input + config -> same values.
"""

from __future__ import annotations

# hashlib: stdlib blake2b/sha256 for deterministic ids and content hashes.
import hashlib  # noqa: F401  # used by make_chunk_id / compute_content_hash

# re: whitespace normalisation before hashing.
import re  # noqa: F401  # used by normalize_for_hash

# dataclass/field: frozen model + fresh dicts per instance.
from dataclasses import dataclass, field

# Any: free-form strategy params / extra info.
from typing import Any

# ElementType: dominant element type of the chunk.
from chunktrunk.models.elements import ElementType


@dataclass(frozen=True, slots=True, kw_only=True)
class Chunk:
    """One retrievable piece of text with full provenance.

    Attributes:
        chunk_id: Deterministic id, see ``make_chunk_id``.
        text: The chunk text exactly as in the source (raw; never prefixed).
        token_count: Tokens in ``text`` according to the configured tokenizer.
        doc_id: Id of the source Document.
        page_start: First page the chunk touches (1-based).
        page_end: Last page the chunk touches.
        char_start: Start offset into ``Document.text`` (inclusive).
        char_end: End offset into ``Document.text`` (exclusive).
        element_type: Dominant element type of the chunk.
        element_ids: Ids of the elements the chunk was built from.
        section_path: Headings from the root down to the chunk's section.
        strategy: Name of the strategy that produced it (e.g. ``"recursive"``).
        content_hash: Hash of the normalised text, see ``compute_content_hash``.
        parent_id: Parent chunk id for parent-child strategies, else None.
        context_text: Optional breadcrumb-prefixed text for embedding. ``text`` stays raw.
        strategy_params: Parameters used (chunk size, overlap, ...), for reproducibility.
        extra: Free-form extras (e.g. table split index/total).
    """

    chunk_id: str
    text: str
    token_count: int
    doc_id: str
    page_start: int
    page_end: int
    char_start: int
    char_end: int
    element_type: ElementType
    element_ids: tuple[str, ...]
    section_path: tuple[str, ...]
    strategy: str
    content_hash: str
    parent_id: str | None = None
    context_text: str | None = None
    strategy_params: dict[str, Any] = field(default_factory=dict)
    extra: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Validate basic invariants.

        Raises:
            ValueError: if ``token_count < 0``, pages are < 1 / inverted, or
                ``char_end < char_start``.
        """
        # TODO: check the invariants above.
        raise NotImplementedError

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-friendly dict (``element_type`` as its string value)."""
        # TODO: plain dict; enum -> value; tuples -> lists.
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Chunk:
        """Rebuild from ``to_dict()`` output (lists -> tuples, str -> ElementType)."""
        # TODO: reverse of to_dict.
        raise NotImplementedError


def normalize_for_hash(text: str) -> str:
    """Normalise text so cosmetic whitespace changes don't change the hash.

    Returns:
        Text with runs of whitespace collapsed to one space and ends stripped.
        (Also consider Unicode NFC normalisation; decide and document.)
    """
    # TODO: use a regex compiled ONCE at module level (design principle).
    raise NotImplementedError


def compute_content_hash(text: str) -> str:
    """Return a hex digest of ``normalize_for_hash(text)``.

    Used by the incremental strategy to detect changed content, so it must be
    stable across runs and platforms.
    """
    # HINT: hashlib.blake2b(..., digest_size=16) is short and fast; encode as UTF-8.
    raise NotImplementedError


def make_chunk_id(doc_id: str, strategy: str, char_start: int, char_end: int) -> str:
    """Return a deterministic chunk id from its identity fields.

    Same inputs must always give the same id (no randomness, no time).
    """
    # HINT: hash a delimited string of the four fields; keep a readable prefix if you like.
    # GOTCHA: use an unambiguous delimiter so ("a1", 2) and ("a", 12) cannot collide.
    raise NotImplementedError
