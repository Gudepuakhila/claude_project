# 03 Design Review: EPMCDMETST-74029

Reviews [02-architecture.md](02-architecture.md) against [01-requirements.md](01-requirements.md).

## Coverage check

| Requirement | Covered by architecture | Status |
|---|---|---|
| FR-1 Filters on results page | UI component | Covered |
| FR-2, FR-3 Filter options | UI filter panel | Covered |
| FR-4 Show matching properties only | Search API filter parameters | Covered |
| FR-5 OR within group | Filter state store and query logic | Covered |
| FR-6 AND across groups | Query logic | Covered |
| FR-7 Deselect updates results | Filter state store and request flow | Covered |
| FR-8 No-results message and Clear filters | UI, data flow step 4 | Covered |
| FR-9 Clear filters resets | Data flow step 5 | Covered |
| FR-10 Independent groups | Filter state store | Covered |
| NFR-1 Results reflect filters | Debounce or apply step | Partly; Q-2 open |
| NFR-2 Filter state visible | URL query string and UI | Covered |

## Findings

- **High: Q-3 unresolved.** The design depends on each property having amenity and type tags. If the data source lacks either tag, FR-4 to FR-6 cannot be met. Owner must confirm the data source before implementation.
- **High: empty group semantics.** The query rule says an empty group means "no constraint". This matches the story's scenarios but is not stated in the story. Add an explicit test.
- **Medium: Q-1 unresolved.** Clear filters visibility is assumed to be always-on when a filter is selected. Confirm before the UI is built.
- **Medium: Q-2 unresolved.** Instant vs apply changes the request flow and the race-condition handling. The design should pick one.
- **Medium: stale responses.** Rapid filter changes can return out-of-order responses. The client must ignore responses for superseded filter states.
- **Low: parameter validation.** Server rejects unknown values (per architecture). Define the error response format.
- **Low: extensibility.** The parameter format must accept out-of-scope filters later without a breaking change.

## Recommendations

1. Confirm Q-3 with the data owner before Phase 4.
2. Decide Q-1 and Q-2 and record the decisions in the architecture file.
3. Add test cases for empty group, deselecting the last filter in a group, and out-of-order responses.
4. Define the API error contract for invalid filter values.

## Verdict

Architecture is sound for the stated scope, but Phase 4 should not start until Q-3 is confirmed and Q-1 and Q-2 are decided.
