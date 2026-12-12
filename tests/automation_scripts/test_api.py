import pytest

from app.data import PROPERTIES
from app.server import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_search_without_filters_returns_all(client):
    body = client.get("/api/search").get_json()
    assert body["count"] == len(PROPERTIES)


def test_search_building_and_internet(client):
    body = client.get("/api/search?amenities=internet&types=building").get_json()
    assert [p["name"] for p in body["results"]] == ["Riverside Apartments"]


def test_search_combines_groups(client):
    body = client.get("/api/search?amenities=wifi&types=hotel").get_json()
    assert [p["name"] for p in body["results"]] == ["Harbour Hotel"]


def test_search_no_results_returns_zero():
    client = create_app([{"id": 5, "name": "Central Lodge", "type": "hotel", "amenities": []}]).test_client()
    body = client.get("/api/search?amenities=wifi").get_json()
    assert body == {"count": 0, "results": []}


def test_search_unknown_value_returns_400(client):
    response = client.get("/api/search?amenities=pool")
    assert response.status_code == 400
    assert "pool" in response.get_json()["error"]


def test_index_serves_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Clear filters" in response.data


def test_tc21_amenity_and_type_with_no_match(client):
    body = client.get("/api/search?amenities=wifi&types=building").get_json()
    assert body == {"count": 0, "results": []}


def test_tc22_unknown_url_value_returns_400(client):
    response = client.get("/api/search?amenities=pool")
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_tc23_case_variant_url_value_is_rejected(client):
    response = client.get("/api/search?amenities=WiFi")
    assert response.status_code == 400


def test_tc24_duplicate_url_values_match_single_value(client):
    single = client.get("/api/search?amenities=wifi").get_json()
    duplicate = client.get("/api/search?amenities=wifi,wifi").get_json()
    assert duplicate == single


def test_tc25_empty_url_value_imposes_no_constraint(client):
    body = client.get("/api/search?amenities=").get_json()
    assert body["count"] == len(PROPERTIES)


def test_tc26_all_amenities_and_types_selected_returns_properties_with_any_amenity(client):
    body = client.get("/api/search?amenities=wifi,breakfast,internet&types=hotel,villa,building").get_json()
    names = sorted(p["name"] for p in body["results"])
    assert names == ["Harbour Hotel", "Hillside Villa", "Old Town Inn", "Riverside Apartments", "Seaside Villa"]


def test_tc34_internet_and_hotel_returns_no_properties(client):
    body = client.get("/api/search?amenities=internet&types=hotel").get_json()
    assert body == {"count": 0, "results": []}
