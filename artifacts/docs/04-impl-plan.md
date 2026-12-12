# 04 Implementation Plan: EPMCDMETST-74029

Based on the implemented [architecture](02-architecture.md) and current [design review](03-design-review.md). The filter UI, API, query-state handling, filtering rules, and most scenario tests already exist; this plan covers remaining decisions and hardening rather than rebuilding those components.

## Task breakdown

Ordered by dependency and priority. Each task has a specific completion check.

| ID | Priority | Task | Requirements | Depends on | Verification / done condition |
|---|---|---|---|---|---|
| T1 | P1 | Confirm whether Internet included and Building are in scope; confirm Internet's relationship to Free Wi-Fi. Update Jira acceptance criteria and FR-11 accordingly. | FR-2, FR-3, FR-11 | Product-owner decision | Jira story contains explicit acceptance scenarios or explicitly excludes the options; requirements and review reflect the decision. |
| T2 | P1 | Confirm the production inventory source and the field/value mapping for property type and amenities. Do not select or add a database without this information. | FR-4, FR-5, FR-6, FR-11, NFR-1 | Data-owner decision; representative records | Data contract identifies source, type/amenity mapping, error behavior, and a representative fixture; reviewed by the data owner. |
| T3 | P1 | Add a cross-layer consistency test for option keys and labels across HTML controls, JavaScript label maps, and Python allowlists. | FR-2, FR-3, FR-11 | T1 | Focused pytest fails on a one-layer option mismatch and passes for the confirmed option set. |
| T4 | P1, blocked | Integrate the confirmed production source behind the existing `create_app` data injection boundary; retain sample data for tests if useful. | FR-4, FR-5, FR-6, FR-11, NFR-1 | T1, T2, source access and approved contract | Integration tests use representative source records and verify unfiltered, amenity, type, and combined searches. Do not start until T2 is resolved. |
| T5 | P2 | Confirm expected inventory size and response-time target; decide whether provider-side filtering, pagination, or bounded results are required. | NFR-1 | Expected usage and volume | Record measurable volume/latency expectations and a decision in the architecture, or document sample-app scope. |
| T6 | P2 | Preserve and run regression coverage for parsing, OR/AND behavior, empty/duplicate values, clear/deselect, reload, failures, and stale responses; add only gaps found after T1. | FR-4 to FR-10, NFR-1, NFR-2 | T1 for final option cases | `pytest` passes and each confirmed requirement maps to a unit, API, or Playwright test. Existing suites include `tests/test_filters.py` and tests under `tests/automation_scripts/`. |

## Dependency order

T1 and T2 are owner decisions and can proceed in parallel. T3 depends on T1. T4 depends on T1 and T2 and remains blocked until the source contract and access are available. T5 can be decided with the data owner. T6 follows confirmed scope and implementation changes.

## Phase 5 boundary

Do not rebuild the existing filter UI or API. Phase 5 should implement only approved, in-scope plan items. If the production source or option scope is unresolved, record the blocker and avoid speculative integration or dependency changes. The options consistency test is independently actionable once T1 is confirmed.

## Out of scope

Price, rating, distance, accessibility, and cancellation filters; sorting; saved filters; map view; choosing a production database or search vendor before the source and scale requirements are known.
