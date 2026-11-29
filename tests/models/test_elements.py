"""Test skeletons for chunktrunk.models.elements. Write the bodies yourself."""

import pytest


# --- BBox -------------------------------------------------------------------
def test_bbox_valid_construction() -> None:
    """A well-formed BBox stores all five fields unchanged."""
    pytest.skip("TODO")


def test_bbox_rejects_page_below_one() -> None:
    """page=0 (or negative) raises ValueError."""
    pytest.skip("TODO")


def test_bbox_rejects_inverted_coordinates() -> None:
    """x0 > x1 or y0 > y1 raises ValueError."""
    pytest.skip("TODO")


def test_bbox_is_frozen() -> None:
    """Assigning to a field raises dataclasses.FrozenInstanceError."""
    pytest.skip("TODO")


def test_bbox_dict_round_trip() -> None:
    """BBox.from_dict(b.to_dict()) == b."""
    pytest.skip("TODO")


# --- LayoutInfo -------------------------------------------------------------
def test_layout_defaults() -> None:
    """LayoutInfo() has None sizes/names and False flags."""
    pytest.skip("TODO")


def test_layout_dict_round_trip() -> None:
    """LayoutInfo survives to_dict/from_dict, including missing keys using defaults."""
    pytest.skip("TODO")


# --- Element invariants -----------------------------------------------------
def test_element_rejects_page_start_below_one() -> None:
    """page_start < 1 raises ValueError."""
    pytest.skip("TODO")


def test_element_rejects_page_end_before_page_start() -> None:
    """page_end < page_start raises ValueError."""
    pytest.skip("TODO")


def test_element_rejects_char_end_before_char_start() -> None:
    """char_end < char_start raises ValueError."""
    pytest.skip("TODO")


def test_element_empty_span_policy() -> None:
    """char_start == char_end behaves as documented (allowed or rejected - decide, then test)."""
    pytest.skip("TODO")


def test_element_defaults() -> None:
    """bbox and section_path default to empty tuples; layout defaults to None."""
    pytest.skip("TODO")


def test_element_is_frozen_and_replace_works() -> None:
    """Direct assignment fails; dataclasses.replace(section_path=...) returns a new element."""
    pytest.skip("TODO")


def test_base_element_type_is_per_subclass() -> None:
    """Each subclass exposes the matching ElementType via the element_type class attribute."""
    pytest.skip("TODO")


# --- Subclasses -------------------------------------------------------------
def test_heading_requires_level() -> None:
    """Heading without level raises TypeError (kw_only required field)."""
    pytest.skip("TODO")


def test_heading_defaults_to_native_source() -> None:
    """Heading.source defaults to 'native' and numbering to None."""
    pytest.skip("TODO")


def test_table_defaults() -> None:
    """Table() rows empty, header_rows 0, caption None."""
    pytest.skip("TODO")


# --- Serialisation ----------------------------------------------------------
@pytest.mark.parametrize(
    "element_kind",
    ["heading", "paragraph", "list", "table", "image", "code", "key_value"],
)
def test_element_dict_round_trip_per_subclass(element_kind: str) -> None:
    """Element.from_dict(e.to_dict()) == e for every subclass, nested BBox/LayoutInfo included."""
    pytest.skip("TODO")


def test_to_dict_contains_type_key() -> None:
    """to_dict() output has 'type' equal to the ElementType value."""
    pytest.skip("TODO")


def test_to_dict_is_json_serialisable() -> None:
    """json.dumps(e.to_dict()) works (no tuples-of-objects, enums or dataclasses left)."""
    pytest.skip("TODO")


def test_from_dict_unknown_type_raises() -> None:
    """Element.from_dict({'type': 'nope', ...}) raises ValueError."""
    pytest.skip("TODO")
