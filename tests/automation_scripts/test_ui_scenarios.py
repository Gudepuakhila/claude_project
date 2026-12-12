"""Positive and negative Playwright scenarios for the accommodation filters (EPMCDMETST-74029)."""

import threading

import pytest
from playwright.sync_api import expect
from werkzeug.serving import make_server

from app.data import PROPERTIES
from app.server import create_app


class LiveServer:
    def __init__(self, properties):
        self.httpd = make_server("127.0.0.1", 0, create_app(properties), threaded=True)
        self.url = f"http://127.0.0.1:{self.httpd.server_port}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def stop(self):
        self.httpd.shutdown()


@pytest.fixture(scope="module")
def server():
    srv = LiveServer(PROPERTIES)
    yield srv
    srv.stop()


ALL = ["Central Lodge", "Harbour Hotel", "Hillside Villa", "Lakeview Retreat", "Old Town Inn", "Riverside Apartments", "Seaside Villa"]


def check(page, group, value):
    page.locator(f'input[name="{group}"][value="{value}"]').check()


def expect_names(page, expected):
    page.wait_for_function(
        """(expected) => [...document.querySelectorAll('#results li')]
              .map((li) => li.textContent.split(' (')[0]).sort().join('|') === expected""",
        arg="|".join(sorted(expected)),
    )


# Positive scenarios

def test_pos01_valid_url_restores_checkboxes_and_results(page, server):
    page.goto(f"{server.url}/?amenities=wifi&types=hotel")
    expect(page.locator('input[name="amenities"][value="wifi"]')).to_be_checked()
    expect(page.locator('input[name="types"][value="hotel"]')).to_be_checked()
    expect_names(page, ["Harbour Hotel"])


def test_pos02_duplicate_values_in_url_are_deduplicated(page, server):
    page.goto(f"{server.url}/?amenities=wifi,wifi")
    expect(page.locator('input[name="amenities"][value="wifi"]')).to_be_checked()
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Seaside Villa"])


def test_pos03_empty_parameter_imposes_no_filter(page, server):
    page.goto(f"{server.url}/?amenities=&types=")
    expect_names(page, ALL)
    expect(page.locator("#clear-filters")).to_be_hidden()


def test_pos04_single_value_boundary_on_both_groups(page, server):
    page.goto(f"{server.url}/?amenities=breakfast&types=villa")
    expect_names(page, ["Hillside Villa"])
    expect(page.locator("#status")).to_have_text("1 result(s)")


# Negative scenarios

def test_neg01_unknown_amenity_in_url_shows_error(page, server):
    page.goto(f"{server.url}/?amenities=pool")
    expect(page.locator("#status")).to_have_text("Unknown amenities value(s): pool")
    expect(page.locator("#results li")).to_have_count(0)
    expect(page.locator("#clear-filters")).to_be_visible()


def test_neg02_case_variant_is_rejected(page, server):
    page.goto(f"{server.url}/?types=Hotel")
    expect(page.locator("#status")).to_have_text("Unknown types value(s): Hotel")
    expect(page.locator("#results li")).to_have_count(0)


def test_neg03_mixed_valid_and_unknown_values_are_rejected(page, server):
    page.goto(f"{server.url}/?amenities=wifi,pool")
    expect(page.locator("#status")).to_have_text("Unknown amenities value(s): pool")
    expect(page.locator("#results li")).to_have_count(0)


def test_neg04_clear_filters_recovers_from_invalid_url(page, server):
    page.goto(f"{server.url}/?types=Hotel")
    expect(page.locator("#status")).to_have_text("Unknown types value(s): Hotel")
    page.locator("#clear-filters").click()
    expect_names(page, ALL)
    expect(page.locator("#clear-filters")).to_be_hidden()


def test_neg05_server_error_response_shows_generic_message(page, server):
    page.goto(server.url)
    expect(page.locator("#results li").first).to_be_visible()
    page.route(
        "**/api/search*",
        lambda route: route.fulfill(status=500, body="Internal error", content_type="text/plain"),
    )
    check(page, "amenities", "wifi")
    expect(page.locator("#status")).to_have_text(
        "Could not load results. Check the connection and try again."
    )


def test_neg06_malformed_json_response_shows_generic_message(page, server):
    page.goto(server.url)
    expect(page.locator("#results li").first).to_be_visible()
    page.route(
        "**/api/search*",
        lambda route: route.fulfill(status=200, body="not json", content_type="application/json"),
    )
    check(page, "types", "villa")
    expect(page.locator("#status")).to_have_text(
        "Could not load results. Check the connection and try again."
    )


def test_tc27_unknown_property_type_in_url_is_rejected_and_recoverable(page, server):
    page.goto(f"{server.url}/?types=cabin")
    expect(page.locator("#status")).to_have_text("Unknown types value(s): cabin")
    expect(page.locator('input[name="types"]:checked')).to_have_count(0)
    page.locator("#clear-filters").click()
    expect_names(page, ALL)


def test_tc28_multiple_amenities_match_either_value(page, server):
    page.goto(server.url)
    check(page, "amenities", "wifi")
    check(page, "amenities", "breakfast")
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Old Town Inn", "Seaside Villa"])


def test_tc29_deselecting_amenity_preserves_type_filter(page, server):
    page.goto(server.url)
    check(page, "amenities", "wifi")
    check(page, "types", "hotel")
    page.locator('input[name="amenities"][value="wifi"]').uncheck()
    expect(page.locator('input[name="types"][value="hotel"]')).to_be_checked()
    expect_names(page, ["Harbour Hotel", "Old Town Inn", "Central Lodge"])


def test_tc30_matching_type_does_not_show_no_results_state(page, server):
    page.goto(server.url)
    check(page, "types", "hotel")
    expect_names(page, ["Harbour Hotel", "Old Town Inn", "Central Lodge"])
    expect(page.locator("#no-results")).to_be_hidden()
    expect(page.locator("#status")).to_have_text("3 result(s)")


def test_tc31_clear_filters_hidden_with_no_selection(page, server):
    page.goto(server.url)
    expect_names(page, ALL)
    expect(page.locator("#clear-filters")).to_be_hidden()


def test_tc32_response_during_debounce_cannot_replace_current_state(page, server):
    held = []

    def hold_wifi_request(route):
        if "amenities=wifi" in route.request.url and not held:
            held.append(route)
            return
        route.continue_()

    page.route("**/api/search*", hold_wifi_request)
    page.goto(server.url)
    expect_names(page, ALL)
    check(page, "amenities", "wifi")
    page.wait_for_timeout(300)
    assert held, "The WiFi request was not intercepted."

    check(page, "types", "hotel")
    held[0].fulfill(response=page.request.get(f"{server.url}/api/search?amenities=wifi"))
    page.wait_for_timeout(25)

    visible_names = sorted(
        item.split(" (")[0] for item in page.locator("#results li").all_text_contents()
    )
    assert visible_names == sorted(ALL), "A response for the superseded selection was rendered."
    expect_names(page, ["Harbour Hotel"])


def test_tc33_failed_search_does_not_present_previous_results_as_current(page, server):
    page.goto(server.url)
    expect_names(page, ALL)
    page.route(
        "**/api/search*",
        lambda route: route.fulfill(status=500, body="Internal error", content_type="text/plain"),
    )
    check(page, "amenities", "wifi")
    expect(page.locator("#status")).to_have_text(
        "Could not load results. Check the connection and try again."
    )
    expect(page.locator("#results li")).to_have_count(0)
