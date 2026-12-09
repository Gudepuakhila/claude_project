# 04 Implementation Plan: EPMCDMETST-74029

Based on [02-architecture.md](02-architecture.md), with decisions D-1 to D-5 and the review in [03-design-review.md](03-design-review.md).

## Task breakdown

Ordered by dependency. Each task has a clear done condition.

| # | Task | Depends on | Done when |
|---|---|---|---|
| T1 | Define filter parameter contract (`amenities`, `types`) and validation rules | none | Contract documented; unknown values produce a 400 error with a defined body |
| T2 | Implement query logic: OR within group, AND across groups, empty group means no constraint | T1 | Unit tests pass for all rows of the filter-rules table in the architecture, including Internet included and Building |
| T3 | Expose search API with filter parameters | T2 | API tests for no filters, single filter, multi-select, combined groups, no results, invalid input |
| T4 | Filter state store on the client; filter state kept in URL query string | T1 | Store unit tests: OR within group, independent groups, deselect last filter in a group |
| T5 | Filter panel UI (Amenities and Property Type groups) | T4 | Filters render with correct labels; selection state matches store |
| T6 | Debounced request flow with stale-response guard | T3, T4 | Only the latest filter state renders; out-of-order responses are ignored |
| T7 | No-results state: message, selected filters still shown, "Clear filters" visible | T5, T6 | Matches FR-8 |
| T8 | Clear filters resets state and restores unfiltered results for the same search | T7 | Matches FR-9 |
| T9 | Playwright + Python UI tests for every story scenario | T5 to T8 | All 12 Gherkin scenarios from the story pass; Internet included and Building scenarios added once Q-6 is answered |
| T10 | Regression check of existing search results behavior with no filters | T3, T6 | Unfiltered results unchanged |

## Priority

- P1 (blocking): T1, T2, T3, T4
- P2 (core UI): T5, T6, T7, T8
- P3 (verification): T9, T10

## Dependency order

T1 → T2 → T3 → T6 (needs T4 too)
T1 → T4 → T5 → T7 → T8
T3, T6, T8 → T9 → T10

## Risks for implementation

- Data source tags (D-3) must be verified against real records before T2 is merged. Confirm with the data owner.
- Q-5 (is "Internet included" separate from "Free Wi-Fi") must be answered before T1 defines the amenity values.
- Stale-response handling (T6) is easy to miss and causes flaky UI tests. Add an explicit test for it.
- Query string sync (T4) must not reset filters on page reload when the URL is valid.

## Out of scope

Price, rating, distance, accessibility, cancellation filters; sorting; saved filters; map view.
