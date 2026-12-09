## Summary

Adds amenity and property-type filters to the accommodation search for story EPMCDMETST-74029. Filters are OR within a group and AND across groups, and their state is kept in the URL. The change includes a Flask JSON search API, a filter-aware client, unit, API and Playwright UI tests for all Gherkin scenarios, Internet included and Building (Q-5, Q-6), and manual cases TC-01 to TC-26.

## Changes Made

- `app/filters.py`: filter parsing and matching logic (new).
- `app/server.py`: Flask app and `/api/search` endpoint (new).
- `app/data.py`: sample property data, to be replaced by the real source (new).
- `app/static/index.html`, `app/static/app.js`, `app/static/styles.css`: filter UI and client state (new).
- `tests/test_filters.py`, `tests/test_api.py`: unit and API tests, including TC-21 to TC-26 (new).
- `tests/test_ui.py`, `tests/test_ui_scenarios.py`: Playwright UI tests for TC-01 to TC-20 and scenarios pos01 to pos04, neg01 to neg06 (new).
- `sdlc/` (CLI, Jira client, report, PR): delivery workflow tooling. `sdlc/pr.py` now raises GitLab merge requests.
- `.gitlab-ci.yml`: test pipeline for merge requests and pushes (new).
- `requirements.txt`: added `requests`, `playwright`, `pytest-playwright`.
- `artifacts/docs/`: phase artifacts 00 to 10.

## Test Evidence

- `py -m pytest -v`: 57 passed, 0 failed, 1 warning (`PytestRemovedIn10Warning` from the pytest-playwright plugin).
  - Unit and API: 27 passed.
  - UI (Playwright, headless Chromium): 30 passed.
- CI run: not yet executed. Link to the pipeline will be added after the first push.

## Known Limitations

- Property data is sample data (D-3). Replace `app/data.py` with the real source.
- Q-4 (acceptance criteria field): the Jira field reports "Not Found"; criteria are taken from the description as Gherkin.
- Client JavaScript is not syntax-checked outside the browser (Node is not installed).
- Tests run on Windows-style local setup; CI image is Linux.
- Debug mode is enabled in `app/server.py` (F-2) and must be turned off before release.
- Daily story-board check and boundary value tests are not included in this change.

## Reviewer Checklist

- [ ] Summary and scope match story EPMCDMETST-74029.
- [ ] Filter rules are correct: OR within a group, AND across groups.
- [ ] All tests pass in the pipeline.
- [ ] No secrets or `.env` values are committed.
- [ ] Known limitations are accepted or tracked.
- [ ] Debug mode (F-2) is addressed before release.
- [ ] Phase 9 and Phase 10 approvals are recorded.

## Changelog

- Added amenity and property-type filters to accommodation search (EPMCDMETST-74029).
