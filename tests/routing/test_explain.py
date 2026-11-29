"""Test skeletons for chunktrunk.routing.explain. Write the bodies yourself."""

import pytest


def test_render_mentions_strategy_confidence_and_reasons() -> None:
    """The text report shows each decision's strategy, confidence and reasons."""
    pytest.skip("TODO")


def test_render_merges_consecutive_sections_with_same_strategy() -> None:
    """Adjacent sections with the same strategy appear as one line/range."""
    pytest.skip("TODO")


def test_render_marks_forced_and_fallback_decisions() -> None:
    """Forced decisions and fallback trials are visibly labelled."""
    pytest.skip("TODO")


def test_render_is_stable() -> None:
    """Rendering the same report twice gives identical text."""
    pytest.skip("TODO")


def test_to_dict_is_json_serialisable() -> None:
    """json.dumps(report.to_dict()) works."""
    pytest.skip("TODO")
