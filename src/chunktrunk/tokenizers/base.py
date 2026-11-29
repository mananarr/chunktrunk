"""Tokenizer protocol: the only thing the rest of the library knows about tokenizers.

Pipeline position: used by config (chunk size from model limit), splitters
(find the size limit), strategies (``token_count``) and the profiler.

Anything with ``name``, ``max_tokens`` and ``count`` is a valid tokenizer, so users
can plug in their own without subclassing.
"""

from __future__ import annotations

# Protocol/runtime_checkable: structural typing, no inheritance required.
from typing import Protocol, runtime_checkable


@runtime_checkable
class Tokenizer(Protocol):
    """Counts tokens the way the user's embedding model would."""

    @property
    def name(self) -> str:
        """Short identifier, e.g. ``"heuristic"`` or ``"tiktoken:cl100k_base"``."""
        ...

    @property
    def max_tokens(self) -> int | None:
        """The embedding model's input limit in tokens, or None if unknown."""
        ...

    def count(self, text: str) -> int:
        """Return the number of tokens in ``text`` (0 for the empty string)."""
        ...
