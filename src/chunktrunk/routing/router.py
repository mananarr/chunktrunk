"""Router: pick a strategy per section, with confidence and an optional fallback trial.

Pipeline position: ``profiles -> Router.route_document -> RoutingDecision per section``.
The pipeline then chunks each section with the chosen strategy.

Behaviour:
    1. Score strategies with the rules (cheap, no chunking).
    2. Confidence = margin between the best and second-best normalised score.
    3. If confidence < ``config.fallback_confidence_threshold`` and fallback is enabled:
       chunk the section with the top 2-3 candidates, score each with the structural
       evaluator, keep the best. This is the ONLY place several strategies run, and only
       for uncertain sections (no brute force).
    4. If the user forced a strategy, skip all of this (``forced=True``).

The router does not import strategies. The trial receives a ``chunk_fn`` callable from
the pipeline, which keeps routing decoupled from chunking.
"""

from __future__ import annotations

# Callable/Sequence: type of the injected chunk function and candidate lists.
from collections.abc import Callable, Sequence

# ChunkConfig: thresholds and the forced strategy.
from chunktrunk.config import ChunkConfig

# Models used in the trial's signature.
from chunktrunk.models.chunk import Chunk
from chunktrunk.models.document import Document
from chunktrunk.models.section import Section

# Profiles and decision objects.
from chunktrunk.profiling.signals import DocumentProfile, SectionProfile
from chunktrunk.routing.explain import RoutingDecision

# ChunkFn: how the router asks the pipeline to chunk a section with a named strategy.
ChunkFn = Callable[[str, Section, Document], list[Chunk]]


def confidence_from_scores(scores: dict[str, float]) -> float:
    """Return a 0.0-1.0 confidence from per-strategy scores.

    Suggestion: normalise scores to sum to 1, then confidence = best - second_best.
    Edge cases: all scores 0 -> 0.0 confidence; a single candidate -> 1.0.
    """
    # TODO: implement; keep it deterministic on ties.
    raise NotImplementedError


class Router:
    """Chooses a strategy per section."""

    def __init__(self, config: ChunkConfig) -> None:
        """Store the config (thresholds, forced strategy, fallback settings)."""
        # TODO: keep config.
        raise NotImplementedError

    def route_section(self, section: SectionProfile, document: DocumentProfile) -> RoutingDecision:
        """Decide a strategy for one section WITHOUT chunking anything.

        Honors ``config.strategy`` (forced). Otherwise uses ``score_strategies``;
        ties break deterministically (e.g. fixed priority order).
        """
        # TODO: forced -> decision(forced=True); else scores -> best -> confidence.
        raise NotImplementedError

    def route_document(self, document: DocumentProfile) -> list[RoutingDecision]:
        """Return one decision per section of ``document`` (``document.sections``)."""
        # TODO: map route_section over the section profiles, in order.
        raise NotImplementedError

    def choose_by_trial(
        self,
        decision: RoutingDecision,
        section: Section,
        doc: Document,
        chunk_fn: ChunkFn,
        candidates: Sequence[str],
    ) -> tuple[RoutingDecision, list[Chunk]]:
        """Fallback: chunk with each candidate, score with the structural evaluator, keep the best.

        Args:
            decision: The low-confidence decision to improve.
            section: The section to chunk.
            doc: Owning document.
            chunk_fn: ``(strategy_name, section, doc) -> chunks``, provided by the pipeline.
            candidates: Strategy names to try (at most ``config.fallback_candidates``).

        Returns:
            ``(new_decision, chunks)``: the decision updated with ``used_fallback=True``
            and ``candidates_tried``, plus the winning chunks (so they aren't recomputed).
        """
        # TODO: use evaluation.structural.evaluate_structure + structural_score.
        # GOTCHA: ties -> deterministic winner; empty chunk lists score worst.
        raise NotImplementedError
