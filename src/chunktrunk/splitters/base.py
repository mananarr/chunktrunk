"""Splitter protocol: how strategies ask "where do I cut this text?".

Pipeline position: strategies call a TextSplitter for the size-driven part of chunking.
The default backend is pure Python (``splitters.python``); fast backends such as Chonkie
can be plugged in later via the ``[fast]`` extra without touching strategies.

Splitters return SPANS (start/end offsets into the input text), not new strings. That
keeps char offsets exact, so chunk offsets can be mapped back to ``Document.text``.
"""

from __future__ import annotations

# dataclass: Span is a tiny immutable value object.
from dataclasses import dataclass

# Protocol/runtime_checkable: structural typing for backends.
from typing import Protocol, runtime_checkable

# Tokenizer: splitters measure size in tokens, not characters.
from chunktrunk.tokenizers.base import Tokenizer


@dataclass(frozen=True, slots=True)
class Span:
    """A half-open character range ``[start, end)`` into the text that was split.

    Attributes:
        start: Inclusive start offset.
        end: Exclusive end offset.
    """

    start: int
    end: int


@runtime_checkable
class TextSplitter(Protocol):
    """Splits a text into spans no larger than a token limit."""

    @property
    def name(self) -> str:
        """Backend name, e.g. ``"python"``."""
        ...

    def split(
        self,
        text: str,
        max_tokens: int,
        overlap_tokens: int,
        tokenizer: Tokenizer,
    ) -> list[Span]:
        """Split ``text`` into spans of at most ``max_tokens`` tokens.

        Args:
            text: Text to split.
            max_tokens: Hard size limit per span.
            overlap_tokens: How many tokens consecutive spans share (0 = none).
            tokenizer: Used to measure size.

        Returns:
            Spans in order that together cover the text (when overlap is 0 they
            do not overlap). Empty text -> empty list.
        """
        ...
