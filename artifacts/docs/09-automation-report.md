# 09 Automation Report: EPMCDMETST-74029

Automates the manual cases in [08-manual-test-cases.md](08-manual-test-cases.md) using pytest, Playwright, and Flask's test client. Tests are located under `tests/automation_scripts/`, with filter unit tests under `tests/`.

## Test files

- [test_ui.py](../../tests/automation_scripts/test_ui.py): 20 Playwright tests for TC-01 to TC-20.
- [test_ui_scenarios.py](../../tests/automation_scripts/test_ui_scenarios.py): 17 Playwright tests (positive/negative URL scenarios and TC-27 to TC-33).
- [test_api.py](../../tests/automation_scripts/test_api.py): 13 API tests, including TC-21 to TC-26 and TC-34.
- [test_filters.py](../../tests/test_filters.py): 15 unit tests for filter logic and parsing.

## Manual-to-automated mapping

| Manual case | Automated test | Result |
|---|---|---|
| TC-01 Free WiFi | `test_tc01_free_wifi_only` | Pass |
| TC-02 Breakfast | `test_tc02_breakfast_only` | Pass |
| TC-03 Amenities OR | `test_tc03_multiple_amenities_or` | Pass |
| TC-04 Hotel | `test_tc04_hotel_only` | Pass |
| TC-05 Villa | `test_tc05_villa_only` | Pass |
| TC-06 Property types OR | `test_tc06_multiple_types_or` | Pass |
| TC-07 Amenity AND type | `test_tc07_amenity_and_type` | Pass |
| TC-08 Combined multi-select | `test_tc08_amenities_and_types_combined` | Pass |
| TC-09 No results | `test_tc09_no_results_message` | Pass |
| TC-10 Clear after no results | `test_tc10_clear_filters_after_no_results` | Pass |
| TC-11 Deselect filter | `test_tc11_deselect_restores_results` | Pass |
| TC-12 Independent groups | `test_tc12_filter_groups_are_independent` | Pass |
| TC-13 Clear button visibility | `test_tc13_clear_button_visibility` | Pass |
| TC-14 Stale response after newer request | `test_tc14_stale_response_is_ignored` | Pass; does not cover the debounce-window case in TC-32 |
| TC-15 Reload preserves state | `test_tc15_filters_survive_reload` | Pass |
| TC-16 Network failure message | `test_tc16_network_failure_message` | Pass; does not assert stale-list handling in TC-33 |
| TC-17 Automatic result updates | `test_tc17_no_apply_button_results_update_automatically` | Pass |
| TC-18 Internet included only | `test_tc18_internet_included_only` | Pass; conditional on product scope |
| TC-19 Building only | `test_tc19_building_only` | Pass; conditional on product scope |
| TC-20 Internet AND Building | `test_tc20_internet_and_building_combined` | Pass; conditional on product scope |
| TC-21 Amenity and type with no match | `test_tc21_amenity_and_type_with_no_match` (API) | Pass |
| TC-22 Unknown amenity URL value | `test_tc22_unknown_url_value_returns_400` (API); `test_neg01_unknown_amenity_in_url_shows_error` (UI) | Pass |
| TC-23 Case-variant URL value | `test_tc23_case_variant_url_value_is_rejected` (API); `test_neg02_case_variant_is_rejected` (UI) | Pass |
| TC-24 Duplicate URL value | `test_tc24_duplicate_url_values_match_single_value` (API); `test_pos02_duplicate_values_in_url_are_deduplicated` (UI) | Pass |
| TC-25 Empty URL value | `test_tc25_empty_url_value_imposes_no_constraint` (API); `test_pos03_empty_parameter_imposes_no_filter` (UI) | Pass |
| TC-26 All amenities and types | `test_tc26_all_amenities_and_types_selected_returns_properties_with_any_amenity` (API) | Pass |
| TC-27 Unknown type URL value and recovery | `test_tc27_unknown_property_type_in_url_is_rejected_and_recoverable` | Pass |
| TC-28 Multiple amenities use OR | `test_tc28_multiple_amenities_match_either_value` | Pass |
| TC-29 Deselecting amenity preserves type | `test_tc29_deselecting_amenity_preserves_type_filter` | Pass |
| TC-30 Matching results hide no-results state | `test_tc30_matching_type_does_not_show_no_results_state` | Pass |
| TC-31 Clear hidden with no selections | `test_tc31_clear_filters_hidden_with_no_selection` | Pass |
| TC-32 Old response during debounce is ignored | `test_tc32_response_during_debounce_cannot_replace_current_state` | Pass after phase-10 fix for F-1 |
| TC-33 Failed request does not show old results as current | `test_tc33_failed_search_does_not_present_previous_results_as_current` | Pass after phase-10 fix for F-2 |
| TC-34 Internet plus non-matching Hotel | `test_tc34_internet_and_hotel_returns_no_properties` (API) | Pass; conditional on product scope |

## Run results

- Initial phase-9 full suite: 65 tests collected; 63 passed, 2 failed (TC-32 and TC-33), 0 skipped.
- Follow-up after phase-10 fixes: 65 passed, 0 failed, 0 skipped in 17.83 seconds.
- Latest passing set: 15 filter unit tests, 13 API tests, and 37 browser tests.
- Warning: One `PytestRemovedIn10Warning` from pytest-playwright about a session-scoped fixture defined as an instance method.
- Browser tests run in headless Chromium on Windows with Python 3.12.10 and pytest 9.2.0.

The initial phase-9 run reproduced both defects. In phase 10, `scheduleUpdate()` began invalidating in-flight request IDs immediately, and HTTP/network error handling began clearing stale results. Focused TC-32/TC-33 verification passed, followed by the green 65-test full suite.

## Limitations

- TC-32 and TC-33 passed after phase-10 UI fixes.
- Internet included and Building cases are executable against the sample dataset but remain conditional until Q-5 and Q-6 are resolved.
- The sample dataset is still in use; production-source integration remains blocked on the decisions in the implementation plan.

## Verdict

Automation maps all 34 manual cases to pytest functions. The current full suite passes; the two issues first exposed by TC-32 and TC-33 were fixed and verified in phase 10.
