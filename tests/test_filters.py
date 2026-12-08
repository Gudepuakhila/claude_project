import pytest

from app.data import PROPERTIES
from app.filters import apply_filters, parse_filters


def names(results):
    return {prop["name"] for prop in results}


def test_no_filters_returns_all():
    assert len(apply_filters(PROPERTIES, set(), set())) == len(PROPERTIES)


def test_single_amenity():
    assert names(apply_filters(PROPERTIES, {"wifi"}, set())) == {"Harbour Hotel", "Seaside Villa", "Hillside Villa"}


def test_amenities_are_or_within_group():
    result = names(apply_filters(PROPERTIES, {"wifi", "breakfast"}, set()))
    assert result == {"Harbour Hotel", "Seaside Villa", "Old Town Inn", "Hillside Villa"}


def test_types_are_or_within_group():
    result = names(apply_filters(PROPERTIES, set(), {"hotel", "villa"}))
    assert result == {p["name"] for p in PROPERTIES}


def test_amenity_and_type_are_and_across_groups():
    assert names(apply_filters(PROPERTIES, {"wifi"}, {"hotel"})) == {"Harbour Hotel"}


def test_multiple_amenities_with_multiple_types():
    result = names(apply_filters(PROPERTIES, {"wifi", "breakfast"}, {"hotel", "villa"}))
    assert result == {"Harbour Hotel", "Seaside Villa", "Old Town Inn", "Hillside Villa"}


def test_no_match_returns_empty():
    central_lodge = [p for p in PROPERTIES if p["name"] == "Central Lodge"]
    assert apply_filters(central_lodge, {"wifi"}, set()) == []


def test_parse_filters_splits_values():
    assert parse_filters("wifi, breakfast", "hotel") == ({"wifi", "breakfast"}, {"hotel"})


def test_parse_filters_empty_is_no_constraint():
    assert parse_filters(None, "") == (set(), set())


@pytest.mark.parametrize("amenities,types", [("pool", None), (None, "cabin")])
def test_parse_filters_rejects_unknown(amenities, types):
    with pytest.raises(ValueError):
        parse_filters(amenities, types)
