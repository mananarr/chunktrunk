"""Explain objects: why the router chose what it chose.

Pipeline position: the router produces ``RoutingDecision``s; the pipeline bundles them
into an ``ExplainReport`` when ``config.explain`` is True.
"""

from __future__ import annotations

# dataclass: plain frozen data holders.
from dataclasses import dataclass

# Any: to_dict return type.
from typing import Any


@dataclass(frozen=True, slots=True, kw_only=True)
class RoutingDecision:
    """The router's decision for one section.

    Attributes:
        section_id: The routed section.
        strategy: The chosen strategy name.
        confidence: 0.0-1.0; margin between the best and second-best score.
        scores: Strategy name -> rule score, for transparency.
        reasons: Human-readable reasons, one per rule that fired
            (e.g. ``"heading_coverage 0.82 >= 0.5 -> hierarchical +0.6"``).
        forced: True if the user forced the strategy (router bypassed).
        used_fallback: True if the low-confidence trial ran.
        candidates_tried: Strategies run during the fallback trial, with their scores.
    """

    section_id: str
    strategy: str
    confidence: float
    scores: dict[str, float]
    reasons: tuple[str, ...]
    forced: bool = False
    used_fallback: bool = False
    candidates_tried: dict[str, float] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dict."""
        # TODO: plain dict; tuples -> lists.
        raise NotImplementedError


@dataclass(frozen=True, slots=True, kw_only=True)
class ExplainReport:
    """All routing decisions for a document.

    Attributes:
        doc_id: The document the report belongs to.
        decisions: One decision per section, in document order.
    """

    doc_id: str
    decisions: tuple[RoutingDecision, ...]

    def render(self) -> str:
        """Return a readable multi-line text report.

        Suggestion: merge consecutive sections with the same strategy into one line,
        show the main signals, confidence and reasons.
        """
        # TODO: build the text; keep it stable (tests compare it).
        raise NotImplementedError

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dict (decisions via ``RoutingDecision.to_dict``)."""
        # TODO: nested dicts.
        raise NotImplementedError
