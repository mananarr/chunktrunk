"""Concrete tokenizers: a dependency-free heuristic and optional real ones.

Pipeline position: ``get_tokenizer`` is called once per run by the pipeline; the
result is passed to splitters/strategies/profiler (built once, reused: design principle).

Optional libraries (``tiktoken``, ``tokenizers``) are imported lazily INSIDE the
adapter constructors, so ``import chunktrunk`` never needs them.
"""

from __future__ import annotations

# re: the heuristic counts word-ish pieces with a precompiled regex.
import re  # noqa: F401  # compile the word/punctuation pattern once

# Tokenizer: the protocol every adapter must satisfy.
from chunktrunk.tokenizers.base import Tokenizer


class HeuristicTokenizer:
    """Cheap, dependency-free approximation of token counts.

    Good enough to size chunks when no real tokenizer is installed. It will be off by
    10-30% versus a real BPE tokenizer, which is why real adapters exist.
    """

    def __init__(self, max_tokens: int | None = None) -> None:
        """Create the tokenizer.

        Args:
            max_tokens: Model input limit, if known.
        """
        # TODO: store max_tokens; compile the regex here (or at module level).
        raise NotImplementedError

    @property
    def name(self) -> str:
        """Return ``"heuristic"``."""
        raise NotImplementedError

    @property
    def max_tokens(self) -> int | None:
        """Return the configured model limit."""
        raise NotImplementedError

    def count(self, text: str) -> int:
        """Estimate the token count of ``text``."""
        # HINT: count regex matches of words and punctuation, then scale for long words
        # (subword tokenizers split them). Or use len(text) / ~4. Pick one, document it.
        raise NotImplementedError


class TiktokenTokenizer:
    """Adapter around ``tiktoken`` (extra: ``chunktrunk[tokenizers]``)."""

    def __init__(self, encoding_name: str = "cl100k_base", max_tokens: int | None = None) -> None:
        """Load the encoding.

        Args:
            encoding_name: A tiktoken encoding name.
            max_tokens: Model input limit, if known.

        Raises:
            ImportError: with an install hint if tiktoken is missing.
        """
        # TODO: lazy-import tiktoken here and call tiktoken.get_encoding(...) ONCE.
        raise NotImplementedError

    @property
    def name(self) -> str:
        """Return ``"tiktoken:<encoding_name>"``."""
        raise NotImplementedError

    @property
    def max_tokens(self) -> int | None:
        """Return the configured model limit."""
        raise NotImplementedError

    def count(self, text: str) -> int:
        """Return the exact token count."""
        # GOTCHA: tiktoken raises on special tokens like "<|endoftext|>" unless allowed;
        # document-text can contain them. Decide how to handle (disallowed_special=()).
        raise NotImplementedError


class HFTokenizer:
    """Adapter around Hugging Face ``tokenizers`` (extra: ``chunktrunk[tokenizers]``).

    Use it to match the tokenizer of your embedding model exactly.
    """

    def __init__(self, model_name_or_path: str, max_tokens: int | None = None) -> None:
        """Load a tokenizer from the Hub or a local ``tokenizer.json``.

        Args:
            model_name_or_path: Hub id (e.g. ``"BAAI/bge-small-en-v1.5"``) or file path.
            max_tokens: Model input limit; if None, try to read it from the model config.

        Raises:
            ImportError: with an install hint if ``tokenizers`` is missing.
        """
        # TODO: lazy-import; Tokenizer.from_pretrained or from_file.
        # GOTCHA: encode(..., add_special_tokens=False) so [CLS]/[SEP] aren't counted.
        raise NotImplementedError

    @property
    def name(self) -> str:
        """Return ``"hf:<model_name_or_path>"``."""
        raise NotImplementedError

    @property
    def max_tokens(self) -> int | None:
        """Return the model limit if known."""
        raise NotImplementedError

    def count(self, text: str) -> int:
        """Return the exact token count."""
        raise NotImplementedError


def get_tokenizer(
    spec: Tokenizer | str | None,
    default_max_tokens: int | None = None,
) -> Tokenizer:
    """Resolve a user-supplied tokenizer spec into a Tokenizer.

    Args:
        spec: Already a Tokenizer -> returned as is. ``None`` -> HeuristicTokenizer.
            ``"tiktoken:<encoding>"`` -> TiktokenTokenizer. ``"hf:<model>"`` -> HFTokenizer.
        default_max_tokens: Model limit to attach when the spec doesn't carry one.

    Returns:
        A ready-to-use tokenizer.

    Raises:
        ValueError: for an unknown spec prefix.
    """
    # TODO: isinstance(spec, Tokenizer) works because the protocol is runtime_checkable.
    # HINT: split a str spec on the first ":" and dispatch.
    raise NotImplementedError
