# 05 Implementation Summary: EPMCDMETST-74029

Implements [04-impl-plan.md](04-impl-plan.md) tasks T1 to T8 (server and client). Adds Internet included and Building. Q-5 confirmed: Internet included is a separate amenity (D-4). Q-6 confirmed: Internet included and Building get their own UI scenarios (T9). Regression check (T10) is left for later.

## Files

- [app/filters.py](../../app/filters.py): parameter parsing and validation (T1), filter logic (T2)
- [app/server.py](../../app/server.py): `GET /api/search` with 400 on unknown values, page serving (T3)
- [app/static/app.js](../../app/static/app.js): filter state in URL, debounced requests, stale-response guard, no-results and Clear filters behavior (T4, T6, T7, T8)
- [app/static/index.html](../../app/static/index.html): filter panel and results (T5)
- [app/data.py](../../app/data.py): sample property data (see note below)
- [tests/test_filters.py](../../tests/test_filters.py), [tests/test_api.py](../../tests/test_api.py): unit and API tests
- [requirements.txt](../../requirements.txt): Flask and pytest
- Internet included (`internet`) and Building (`building`) added to filter options, data, UI, and labels; `app/data.py` has a new sample property "Riverside Apartments" for these.
- [tests/test_ui.py](../../tests/test_ui.py), [tests/test_ui_scenarios.py](../../tests/test_ui_scenarios.py): "Riverside Apartments" added to the all-results list.
- [tests/test_ui.py](../../tests/test_ui.py): TC-18 (Internet included only), TC-19 (Building only), TC-20 (Internet included and Building combined).

## Test results

- `py -m pytest tests/test_filters.py tests/test_api.py -q`: 21 passed.
- `py -m pytest tests/test_ui.py tests/test_ui_scenarios.py`: 30 passed (chromium), 1 warning (pytest-playwright fixture deprecation, not a test failure).
- `py -m pytest tests -q`: 51 passed, 0 failed.

## Decisions applied

- D-1: Clear filters is shown whenever any filter is selected (client `renderControls`).
- D-2: Instant updates with a 250 ms debounce.
- D-3: Sample data carries both amenity and type tags for every property.

## Known gaps

- `app/data.py` is sample data. The real data source must replace it.
- The client JavaScript is not covered by automated tests yet. Playwright tests are planned in Phase 9.
- The stale-response guard (T6) is implemented but not yet tested.
- Out-of-scope filters are not implemented.
- Q-5 and Q-6 are confirmed by the human. The Gherkin scenarios in the Jira story do not yet cover Internet included or Building; the UI tests TC-18 to TC-20 do.
- Jira title still lists the old options.
