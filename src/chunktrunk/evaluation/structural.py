"""Structural chunk-quality checks: no models, no API keys, deterministic.

Pipeline position: standalone. Takes chunks (and the config for the size limit) and
returns a report. Also provides the single ``structural_score`` the router's fallback
trial uses to pick the best of several strategies.

v0.1.0 subset: mid-sentence cuts, size distribution (incl. over-limit rate), % chunks
with section_path. Later phases add: tables split without headers, orphan headings,
duplicate/near-empty chunks, intrinsic metrics (credit: ekimetrics/adaptive-chunking, MIT;
we do NOT use their coreference metric) and retrieval metrics.

Gotchas: define "mid-sentence cut" precisely (chunk does not end with ., !, ?, closing
quote/bracket, or a heading) and keep it language-light; abbreviations ("Dr.") make
sentence detection imperfect, so say so in the docstring of your implementation.
"""

from __future__ import annotations

# Sequence: functions accept any ordered collection of chunks.
from collections.abc import Sequence

# dataclass: result holders.
from dataclasses import dataclass

# ChunkConfig: the size limit for the over-limit rate.
from chunktrunk.config import ChunkConfig

# Chunk: the thing being evaluated.
from chunktrunk.models.chunk import Chunk


@dataclass(frozen=True, slots=True)
class SizeStats:
    """Distribution of chunk sizes in tokens.

    Attributes:
        count: Number of chunks.
        mean: Mean tokens per chunk.
        median: Median tokens per chunk.
        minimum: Smallest chunk.
        maximum: Largest chunk.
        stdev: Population standard deviation (0.0 for fewer than 2 chunks).
    """

    count: int
    mean: float
    median: float
    minimum: int
    maximum: int
    stdev: float


@dataclass(frozen=True, slots=True)
class StructuralReport:
    """Results of the structural checks.

    Attributes:
        n_chunks: Number of chunks evaluated.
        mid_sentence_cut_rate: Fraction of chunks that end mid-sentence (0.0-1.0).
        size: Token-size distribution.
        over_limit_rate: Fraction of chunks above the configured chunk size.
        section_path_coverage: Fraction of chunks with a non-empty section_path.
    """

    n_chunks: int
    mid_sentence_cut_rate: float
    size: SizeStats
    over_limit_rate: float
    section_path_coverage: float


def mid_sentence_cut_rate(chunks: Sequence[Chunk]) -> float:
    """Return the fraction of chunks that end in the middle of a sentence.

    Empty input -> 0.0.
    """
    # TODO: define the "ends cleanly" test (see module docstring) and count the failures.
    raise NotImplementedError


def size_distribution(chunks: Sequence[Chunk]) -> SizeStats:
    """Return token-size statistics. Empty input -> all zeros."""
    # HINT: the stdlib ``statistics`` module covers mean/median/pstdev.
    raise NotImplementedError


def section_path_coverage(chunks: Sequence[Chunk]) -> float:
    """Return the fraction of chunks with a non-empty ``section_path``. Empty -> 0.0."""
    # TODO: one-liner once you decide about the empty case.
    raise NotImplementedError


def evaluate_structure(chunks: Sequence[Chunk], config: ChunkConfig) -> StructuralReport:
    """Run all structural checks and bundle the results."""
    # TODO: call the three functions above; over_limit_rate uses config.chunk_size_tokens().
    raise NotImplementedError


def structural_score(report: StructuralReport) -> float:
    """Collapse a report into ONE number in [0, 1] (higher = better).

    Used by the router's fallback trial to compare strategies. Keep the formula simple,
    documented and monotonic: fewer mid-sentence cuts, fewer over-limit chunks, higher
    section_path coverage, and a tighter size distribution all raise the score.
    """
    # TODO: weighted combination; document the weights in this docstring when you pick them.
    raise NotImplementedError
