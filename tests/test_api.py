import pytest

from app.server import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_search_without_filters_returns_all(client):
    body = client.get("/api/search").get_json()
    assert body["count"] == 6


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
