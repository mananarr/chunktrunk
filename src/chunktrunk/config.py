"""ChunkConfig: every user-facing knob in one frozen dataclass.

Pipeline position: created once by the user (or defaulted) and passed to every stage.
Everything is overridable; the defaults are derived (PLAN.md D5, D13):

    * chunk size  = ``size_ratio`` (default 0.6) x the embedding model's max tokens,
      unless ``max_chunk_tokens`` is set explicitly.
    * overlap     = 0 for structure-based strategies, ~10-15% for fixed/recursive,
      unless ``overlap_ratio`` is set explicitly.

Invalid values raise ValueError immediately (PLAN.md D15) rather than failing deep
inside the pipeline.
"""

from __future__ import annotations

# dataclass/replace: frozen config + the helper that makes modified copies.
from dataclasses import dataclass, replace  # noqa: F401  # replace used by with_overrides

# Any: with_overrides accepts arbitrary field names.
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    # Tokenizer is only used in annotations; avoids a runtime import cycle.
    from chunktrunk.tokenizers.base import Tokenizer

# Strategies that follow document structure and therefore default to zero overlap.
STRUCTURE_STRATEGIES: frozenset[str] = frozenset({"hierarchical"})

# Default overlap (fraction of chunk size) for size-based strategies. Within 10-15%.
DEFAULT_OVERLAP_RATIO: float = 0.12


@dataclass(frozen=True, slots=True, kw_only=True)
class ChunkConfig:
    """All options for a chunking run.

    Attributes:
        strategy: Force one strategy by name; None = let the router decide.
        tokenizer: A Tokenizer, a spec string (``"tiktoken:cl100k_base"``,
            ``"hf:<model>"``) or None for the built-in heuristic.
        model_max_tokens: Max input tokens of the embedding model.
        size_ratio: Fraction of ``model_max_tokens`` used as chunk size (0.5-0.7 typical).
        max_chunk_tokens: Explicit chunk size; overrides the derived value.
        overlap_ratio: Explicit overlap fraction (0 <= r < 1); overrides strategy defaults.
        min_chunk_tokens: Chunks smaller than this are merged into a neighbour when possible.
        explain: If True the result carries an ExplainReport.
        fallback: Allow the low-confidence trial of several strategies.
        fallback_confidence_threshold: Router confidence below this triggers the trial.
        fallback_candidates: How many strategies the trial may run (2-3).
        heading_size_ratio: A line is a heading candidate if font size >= body size x this.
        max_heading_level: Deepest heading level the structure stage will assign.
        min_heading_coverage: Router threshold: share of text under real headings above
            which structure-based chunking is preferred.
        long_paragraph_tokens: Router threshold: average paragraph length (tokens) above
            which paragraphs are treated as "long".
    """

    strategy: str | None = None
    tokenizer: Tokenizer | str | None = None
    model_max_tokens: int = 512
    size_ratio: float = 0.6
    max_chunk_tokens: int | None = None
    overlap_ratio: float | None = None
    min_chunk_tokens: int = 20
    explain: bool = False
    fallback: bool = True
    fallback_confidence_threshold: float = 0.2
    fallback_candidates: int = 3
    heading_size_ratio: float = 1.15
    max_heading_level: int = 6
    min_heading_coverage: float = 0.5
    long_paragraph_tokens: int = 400

    def __post_init__(self) -> None:
        """Validate all values.

        Raises:
            ValueError: for non-positive sizes, ratios outside their range,
                ``fallback_candidates`` not in [2, 3], or an unknown ``strategy`` name
                (check against the strategy registry lazily to avoid import cycles).
        """
        # TODO: check each field's range and raise ValueError with the field name in the message.
        raise NotImplementedError

    def chunk_size_tokens(self) -> int:
        """Return the effective chunk size in tokens.

        ``max_chunk_tokens`` if set, else ``int(model_max_tokens * size_ratio)``.
        """
        # TODO: implement the rule above.
        raise NotImplementedError

    def overlap_tokens(self, strategy: str) -> int:
        """Return the effective overlap in tokens for ``strategy``.

        Rules: explicit ``overlap_ratio`` wins; otherwise 0 for names in
        ``STRUCTURE_STRATEGIES`` and ``DEFAULT_OVERLAP_RATIO`` for the rest.
        """
        # TODO: implement; remember overlap must stay well below the chunk size.
        raise NotImplementedError

    def with_overrides(self, **changes: Any) -> ChunkConfig:
        """Return a copy with some fields changed (frozen objects can't be edited).

        Raises:
            TypeError: for unknown field names.
            ValueError: if the new values fail validation.
        """
        # HINT: dataclasses.replace does exactly this and re-runs __post_init__.
        raise NotImplementedError
