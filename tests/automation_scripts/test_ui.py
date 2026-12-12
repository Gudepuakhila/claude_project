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


@pytest.fixture(scope="module")
def empty_server():
    srv = LiveServer([{"id": 1, "name": "Plain Inn", "type": "hotel", "amenities": []}])
    yield srv
    srv.stop()


ALL = ["Central Lodge", "Harbour Hotel", "Hillside Villa", "Lakeview Retreat", "Old Town Inn", "Riverside Apartments", "Seaside Villa"]


def check(page, group, value):
    page.locator(f'input[name="{group}"][value="{value}"]').check()


def uncheck(page, group, value):
    page.locator(f'input[name="{group}"][value="{value}"]').uncheck()


def expect_names(page, expected):
    page.wait_for_function(
        """(expected) => [...document.querySelectorAll('#results li')]
              .map((li) => li.textContent.split(' (')[0]).sort().join('|') === expected""",
        arg="|".join(sorted(expected)),
    )


def open_page(page, url):
    page.goto(url)
    expect(page.locator("#results li").first).to_be_visible()


def test_tc01_free_wifi_only(page, server):
    open_page(page, server.url)
    check(page, "amenities", "wifi")
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Seaside Villa"])


def test_tc02_breakfast_only(page, server):
    open_page(page, server.url)
    check(page, "amenities", "breakfast")
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Old Town Inn"])


def test_tc03_multiple_amenities_or(page, server):
    open_page(page, server.url)
    check(page, "amenities", "wifi")
    check(page, "amenities", "breakfast")
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Old Town Inn", "Seaside Villa"])


def test_tc04_hotel_only(page, server):
    open_page(page, server.url)
    check(page, "types", "hotel")
    expect_names(page, ["Central Lodge", "Harbour Hotel", "Old Town Inn"])


def test_tc05_villa_only(page, server):
    open_page(page, server.url)
    check(page, "types", "villa")
    expect_names(page, ["Hillside Villa", "Lakeview Retreat", "Seaside Villa"])


def test_tc06_multiple_types_or(page, server):
    open_page(page, server.url)
    check(page, "types", "hotel")
    check(page, "types", "villa")
    expect_names(page, ALL)


def test_tc07_amenity_and_type(page, server):
    open_page(page, server.url)
    check(page, "amenities", "wifi")
    check(page, "types", "hotel")
    expect_names(page, ["Harbour Hotel"])


def test_tc08_amenities_and_types_combined(page, server):
    open_page(page, server.url)
    check(page, "amenities", "wifi")
    check(page, "amenities", "breakfast")
    check(page, "types", "hotel")
    check(page, "types", "villa")
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Old Town Inn", "Seaside Villa"])


def test_tc09_no_results_message(page, empty_server):
    open_page(page, empty_server.url)
    check(page, "amenities", "wifi")
    expect(page.locator("#no-results")).to_be_visible()
    expect(page.locator("#results li")).to_have_count(0)
    expect(page.locator('input[name="amenities"][value="wifi"]')).to_be_checked()
    expect(page.locator("#clear-filters")).to_be_visible()


def test_tc10_clear_filters_after_no_results(page, empty_server):
    open_page(page, empty_server.url)
    check(page, "amenities", "wifi")
    expect(page.locator("#no-results")).to_be_visible()
    page.locator("#clear-filters").click()
    expect(page.locator("#no-results")).to_be_hidden()
    expect_names(page, ["Plain Inn"])


def test_tc11_deselect_restores_results(page, server):
    open_page(page, server.url)
    check(page, "amenities", "wifi")
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Seaside Villa"])
    uncheck(page, "amenities", "wifi")
    expect_names(page, ALL)


def test_tc12_filter_groups_are_independent(page, server):
    open_page(page, server.url)
    check(page, "amenities", "wifi")
    check(page, "types", "villa")
    uncheck(page, "types", "villa")
    expect(page.locator('input[name="amenities"][value="wifi"]')).to_be_checked()
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Seaside Villa"])


def test_tc13_clear_button_visibility(page, server):
    open_page(page, server.url)
    expect(page.locator("#clear-filters")).to_be_hidden()
    check(page, "types", "hotel")
    expect(page.locator("#clear-filters")).to_be_visible()
    uncheck(page, "types", "hotel")
    expect(page.locator("#clear-filters")).to_be_hidden()
    check(page, "types", "hotel")
    expect(page.locator("#clear-filters")).to_be_visible()


def test_tc14_stale_response_is_ignored(page, server):
    held = []

    def handle(route):
        url = route.request.url
        if "amenities=wifi" in url and "types=" not in url and not held:
            held.append(route)
            return
        route.continue_()

    page.route("**/api/search*", handle)
    open_page(page, server.url)
    check(page, "amenities", "wifi")
    page.wait_for_timeout(400)
    check(page, "types", "hotel")
    expect_names(page, ["Harbour Hotel"])

    held[0].fulfill(response=page.request.get(f"{server.url}/api/search?amenities=wifi"))
    page.wait_for_timeout(300)
    expect_names(page, ["Harbour Hotel"])


def test_tc15_filters_survive_reload(page, server):
    open_page(page, server.url)
    check(page, "types", "hotel")
    check(page, "amenities", "wifi")
    expect_names(page, ["Harbour Hotel"])
    page.reload()
    expect(page.locator('input[name="types"][value="hotel"]')).to_be_checked()
    expect(page.locator('input[name="amenities"][value="wifi"]')).to_be_checked()
    expect_names(page, ["Harbour Hotel"])


def test_tc16_network_failure_message(page, server):
    open_page(page, server.url)
    page.route("**/api/search*", lambda route: route.abort())
    check(page, "amenities", "wifi")
    expect(page.locator("#status")).to_have_text(
        "Could not load results. Check the connection and try again."
    )


def test_tc17_no_apply_button_results_update_automatically(page, server):
    open_page(page, server.url)
    expect(page.locator("button")).to_have_count(1)
    check(page, "amenities", "breakfast")
    expect_names(page, ["Harbour Hotel", "Hillside Villa", "Old Town Inn"])


def test_tc18_internet_included_only(page, server):
    open_page(page, server.url)
    check(page, "amenities", "internet")
    expect_names(page, ["Riverside Apartments"])


def test_tc19_building_only(page, server):
    open_page(page, server.url)
    check(page, "types", "building")
    expect_names(page, ["Riverside Apartments"])


def test_tc20_internet_and_building_combined(page, server):
    open_page(page, server.url)
    check(page, "amenities", "internet")
    check(page, "types", "building")
    expect_names(page, ["Riverside Apartments"])
