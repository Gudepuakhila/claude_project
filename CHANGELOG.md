# Changelog

## Unreleased

### Added
- Amenity filters (Free WiFi, Breakfast included, Internet included) and property-type filters (Hotel, Villa, Building) on accommodation search (EPMCDMETST-74029).
- Filter rules: OR within a group, AND across groups.
- Filter state stored in the URL; results update after a short debounce.
- No-results message and Clear filters action.
- Added individual skills for SDLC phases 0–10 and updated the pipeline skill index.
- Added 34 traced manual test cases and an Excel execution workbook.
- Organized API and Playwright scripts under `tests/automation_scripts/`; filter unit tests remain under `tests/`.
- Test suite: 65 tests (15 unit, 13 API, 37 browser); all pass. Regression cases TC-32/F-1 and TC-33/F-2 cover debounce races and stale results after request failures.
- GitLab CI test pipeline.
