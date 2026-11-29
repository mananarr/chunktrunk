"""Test skeletons for chunktrunk.routing.rules. Write the bodies yourself."""

import pytest


def test_strong_headings_favour_hierarchical() -> None:
    """High heading coverage + real headings gives hierarchical the top score."""
    pytest.skip("TODO")


def test_long_paragraphs_without_headings_favour_recursive() -> None:
    """No headings and long paragraphs gives recursive the top score."""
    pytest.skip("TODO")


def test_no_structure_favours_fixed() -> None:
    """No headings and very short fragments gives fixed the top score."""
    pytest.skip("TODO")


def test_all_candidates_present_in_scores() -> None:
    """Scores contain hierarchical, recursive and fixed even when some are 0.0."""
    pytest.skip("TODO")


def test_every_fired_rule_has_a_reason() -> None:
    """Each non-zero contribution adds a readable reason string."""
    pytest.skip("TODO")


def test_thresholds_come_from_config() -> None:
    """Changing config.min_heading_coverage changes the outcome for a borderline profile."""
    pytest.skip("TODO")


def test_scores_are_deterministic() -> None:
    """Same inputs give identical scores and reason order."""
    pytest.skip("TODO")
