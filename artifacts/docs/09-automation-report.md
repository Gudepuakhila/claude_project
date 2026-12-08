# 09 Automation Report: EPMCDMETST-74029

Automates the cases in [08-manual-test-cases.md](08-manual-test-cases.md) with Playwright (Python) and pytest.

## Setup

- Added `playwright` and `pytest-playwright` to the venv and to [requirements.txt](../../requirements.txt).
- Installed Chromium with `python -m playwright install chromium`.

## Test file

- [tests/test_ui.py](../../tests/test_ui.py): 17 tests.
- Each test starts the Flask app on a random local port (`LiveServer`). The no-results cases use a one-property dataset; all other cases use `app/data.py`.

## Mapping

| Manual case | Automated test | Result |
|---|---|---|
| TC-01 Free WiFi | test_tc01_free_wifi_only | Pass |
| TC-02 Breakfast | test_tc02_breakfast_only | Pass |
| TC-03 Amenities OR | test_tc03_multiple_amenities_or | Pass |
| TC-04 Hotel | test_tc04_hotel_only | Pass |
| TC-05 Villa | test_tc05_villa_only | Pass |
| TC-06 Types OR | test_tc06_multiple_types_or | Pass |
| TC-07 Amenity AND type | test_tc07_amenity_and_type | Pass |
| TC-08 Combined | test_tc08_amenities_and_types_combined | Pass |
| TC-09 No results | test_tc09_no_results_message | Pass |
| TC-10 Clear after no results | test_tc10_clear_filters_after_no_results | Pass |
| TC-11 Deselect | test_tc11_deselect_restores_results | Pass |
| TC-12 Groups independent | test_tc12_filter_groups_are_independent | Pass |
| TC-13 Clear button visibility | test_tc13_clear_button_visibility | Pass |
| TC-14 Stale response ignored | test_tc14_stale_response_is_ignored | Pass |
| TC-15 Reload keeps filters | test_tc15_filters_survive_reload | Pass |
| TC-16 Network failure | test_tc16_network_failure_message | Pass |
| TC-17 No apply button | test_tc17_no_apply_button_results_update_automatically | Pass |

## How the stale-response test works

The first request for `amenities=wifi` is held open. A second filter change (hotel) is answered immediately. The held response is then released with the older data. The test checks that the page still shows the newer result. This covers the `latestRequestId` guard in [app.js](../../app/static/app.js).

## Results

- UI tests: 17 passed, 0 failed (about 10 s).
- Full suite (`python -m pytest`): 33 passed (16 backend, 17 UI).
- Warning: `PytestRemovedIn10Warning` about session-scoped fixtures defined as instance methods. It comes from the pytest-playwright plugin, not from project code.

## Gaps

- Tests run in headless Chromium on Windows only.
- Node is not installed, so the JavaScript was not syntax-checked separately; the UI tests exercise it in the browser.
- Sample data is still in use (D-3). Tests must be updated when the real data source is added.
- Q-4 (acceptance criteria field) remains open.

## Verdict

Pass. All 13 Gherkin scenarios, the additional cases, and the stale-response guard are automated and passing.
