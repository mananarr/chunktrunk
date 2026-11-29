"""Test skeletons for chunktrunk.routing.router. Write the bodies yourself."""

import pytest


def test_confidence_single_candidate_is_one() -> None:
    """One candidate gives confidence 1.0."""
    pytest.skip("TODO")


def test_confidence_all_zero_scores_is_zero() -> None:
    """All-zero scores give 0.0 confidence (no division by zero)."""
    pytest.skip("TODO")


def test_confidence_is_margin_between_top_two() -> None:
    """A clear winner has higher confidence than a near tie; always within [0, 1]."""
    pytest.skip("TODO")


def test_forced_strategy_bypasses_rules() -> None:
    """config.strategy='fixed' gives decision.forced True and strategy 'fixed' everywhere."""
    pytest.skip("TODO")


def test_route_document_one_decision_per_section_in_order() -> None:
    """route_document returns decisions matching the section order."""
    pytest.skip("TODO")


def test_ties_break_deterministically() -> None:
    """Equal scores always resolve to the same strategy."""
    pytest.skip("TODO")


def test_routing_runs_no_chunking() -> None:
    """route_section works with only profiles (no Document needed)."""
    pytest.skip("TODO")


def test_trial_not_used_when_confident() -> None:
    """High confidence never calls chunk_fn."""
    pytest.skip("TODO")


def test_trial_runs_only_limited_candidates() -> None:
    """chunk_fn is called at most config.fallback_candidates times."""
    pytest.skip("TODO")


def test_trial_picks_best_scoring_strategy() -> None:
    """With a fake chunk_fn, the strategy whose chunks score highest wins."""
    pytest.skip("TODO")


def test_trial_marks_decision_and_returns_winning_chunks() -> None:
    """The returned decision has used_fallback True and candidates_tried filled in."""
    pytest.skip("TODO")


def test_trial_disabled_by_config() -> None:
    """config.fallback=False means the pipeline never triggers the trial."""
    pytest.skip("TODO")


def test_trial_empty_chunk_list_scores_worst() -> None:
    """A candidate returning no chunks never beats one that returns chunks."""
    pytest.skip("TODO")
