"""End-to-end test skeletons for chunktrunk.pipeline. Write the bodies yourself.

These use the fixture PDFs from tests/conftest.py and are the v0.1.0 acceptance tests.
"""

from pathlib import Path

import pytest


def test_chunk_simple_report_end_to_end(simple_report_pdf: Path) -> None:
    """chunk(path) returns a non-empty list of Chunks."""
    pytest.skip("TODO")


def test_every_chunk_has_all_required_metadata(simple_report_pdf: Path) -> None:
    """text, token_count, doc_id, pages, offsets, type, section_path, strategy, hash are set."""
    pytest.skip("TODO")


def test_offsets_round_trip(simple_report_pdf: Path) -> None:
    """For non-overlapping chunks, result.document.text[start:end] == chunk.text."""
    pytest.skip("TODO")


def test_section_paths_are_attached(numbered_paper_pdf: Path) -> None:
    """Chunks from a numbered paper carry non-empty section_path values."""
    pytest.skip("TODO")


def test_rebuilds_hierarchy_when_no_outline(simple_report_pdf: Path) -> None:
    """Headings are inferred from layout when the PDF has no native outline."""
    pytest.skip("TODO")


def test_router_picks_different_strategies_across_fixtures(
    simple_report_pdf: Path, no_structure_pdf: Path
) -> None:
    """A structured PDF and an unstructured PDF are routed to different strategies."""
    pytest.skip("TODO")


def test_explain_report_present_only_when_requested(simple_report_pdf: Path) -> None:
    """chunk_document(explain=False).explain is None; with explain=True it lists every section."""
    pytest.skip("TODO")


def test_explain_lists_signals_behind_each_choice(simple_report_pdf: Path) -> None:
    """The rendered report names the signals/reasons for each decision."""
    pytest.skip("TODO")


def test_forced_strategy_bypasses_router(simple_report_pdf: Path) -> None:
    """strategy='fixed' makes every chunk.strategy == 'fixed' and decisions forced."""
    pytest.skip("TODO")


def test_deterministic_across_runs(simple_report_pdf: Path) -> None:
    """Two runs give identical routing, chunk ids and content hashes."""
    pytest.skip("TODO")


def test_unknown_extension_raises_lookup_error(tmp_path: Path) -> None:
    """chunk('file.xyz') raises LookupError."""
    pytest.skip("TODO")


def test_missing_file_raises(tmp_path: Path) -> None:
    """chunk on a nonexistent path raises FileNotFoundError."""
    pytest.skip("TODO")


def test_chunk_overrides_are_applied(simple_report_pdf: Path) -> None:
    """chunk(path, max_chunk_tokens=100) caps chunk sizes accordingly."""
    pytest.skip("TODO")


def test_no_chunk_crosses_section_boundary(simple_report_pdf: Path) -> None:
    """Every chunk lies within one section (same section_path throughout)."""
    pytest.skip("TODO")
