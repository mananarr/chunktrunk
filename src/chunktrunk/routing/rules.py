"""Routing rules: signals -> a score per strategy, with a reason for each point given.

Pipeline position: ``SectionProfile + DocumentProfile -> score_strategies -> scores``,
consumed by ``Router``. Rules are plain, transparent, deterministic (PLAN.md D7):
no learned model, so every decision can be explained in one sentence.

v0.1.0 candidates: ``hierarchical``, ``recursive``, ``fixed``. Starting intuition
(tune against the fixtures, don't treat as truth):
    * real headings + decent coverage            -> hierarchical
    * few/no headings, long paragraphs           -> recursive
    * no structure at all or very short fragments -> fixed (safest baseline)

Gotchas: scores must be comparable across rules (pick a common scale, e.g. 0-1); keep
thresholds in ChunkConfig, never hard-coded here; the result must be deterministic and
independent of dict ordering.
"""

from __future__ import annotations

# dataclass: a rule's output record.
from dataclasses import dataclass

# ChunkConfig: all thresholds live there.
from chunktrunk.config import ChunkConfig

# Profiles: the signals rules read.
from chunktrunk.profiling.signals import DocumentProfile, SectionProfile


@dataclass(frozen=True, slots=True)
class RuleResult:
    """One rule's contribution.

    Attributes:
        strategy: Strategy the rule votes for.
        score: Points added to that strategy.
        reason: Human-readable explanation (goes into the ExplainReport).
    """

    strategy: str
    score: float
    reason: str


def evaluate_rules(
    section: SectionProfile, document: DocumentProfile, config: ChunkConfig
) -> list[RuleResult]:
    """Run every rule and return the contributions that fired.

    Returns:
        A list of RuleResult (empty if no rule fires; the router then needs a default).
    """
    # TODO: write one small function per rule, call them here in a fixed order.
    raise NotImplementedError


def score_strategies(
    section: SectionProfile, document: DocumentProfile, config: ChunkConfig
) -> tuple[dict[str, float], tuple[str, ...]]:
    """Sum rule contributions per strategy.

    Returns:
        ``(scores, reasons)``: strategy -> total score (include every candidate, even
        with 0.0), and the reasons of the rules that fired.
    """
    # TODO: aggregate evaluate_rules(); make sure all three strategies appear in scores.
    raise NotImplementedError
