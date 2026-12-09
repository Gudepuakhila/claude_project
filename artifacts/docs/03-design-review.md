# 03 Design Review: EPMCDMETST-74029

Reviews [02-architecture.md](02-architecture.md) against [01-requirements.md](01-requirements.md).

## Coverage check

| Requirement | Covered by architecture | Status |
|---|---|---|
| FR-1 Filters on results page | UI component | Covered |
| FR-2, FR-3 Filter options | UI filter panel (includes Internet included and Building) | Covered |
| FR-4 Show matching properties only | Search API filter parameters | Covered |
| FR-5 OR within group | Filter state store and query logic | Covered |
| FR-6 AND across groups | Query logic | Covered |
| FR-7 Deselect updates results | Filter state store and request flow | Covered |
| FR-8 No-results message and Clear filters | UI, data flow step 4 | Covered |
| FR-9 Clear filters resets | Data flow step 5 | Covered |
| FR-10 Independent groups | Filter state store | Covered |
| NFR-1 Results reflect filters | Debounce or apply step | Partly; Q-2 open |
| NFR-2 Filter state visible | URL query string and UI | Covered |
| FR-11 Internet included and Building use same rules | Query logic and filter state store | Covered; no test scenarios yet |

## Findings

- **High: Q-3 unresolved.** The design depends on each property having amenity and type tags. If the data source lacks either tag, FR-4 to FR-6 cannot be met. Owner must confirm the data source before implementation. Architecture D-3 records this as a decision, but it is still an assumption.
- **High: Q-5 unresolved.** "Internet included" may duplicate "Free Wi-Fi". If it is a separate tag, the data source must carry it; otherwise FR-2 and FR-5 cannot be verified.
- **High: empty group semantics.** The query rule says an empty group means "no constraint". This matches the story's scenarios but is not stated in the story. Add an explicit test.
- **Medium: Q-1 unresolved.** Clear filters visibility is assumed to be always-on when a filter is selected. Confirm before the UI is built.
- **Medium: Q-2 unresolved.** Instant vs apply changes the request flow and the race-condition handling. The design should pick one.
- **Medium: Q-6 unresolved.** "Building" has no Gherkin scenarios, so FR-11 has no acceptance test. Add scenarios before Phase 4.
- **Medium: stale responses.** Rapid filter changes can return out-of-order responses. The client must ignore responses for superseded filter states.
- **Low: parameter validation.** Server rejects unknown values (per architecture). Define the error response format.
- **Low: extensibility.** The parameter format must accept out-of-scope filters later without a breaking change.

## Recommendations

1. Confirm Q-3 and Q-5 with the data owner before Phase 4.
2. Confirm D-1 and D-2 (Q-1, Q-2) with the human approver, and record the decisions in the architecture file.
3. Add test cases for empty group, deselecting the last filter in a group, out-of-order responses, and Building / Internet included (Q-6).
4. Define the API error contract for invalid filter values.
5. Update the Jira title so it matches the description.

## Verdict

Architecture is sound for the stated scope, but Phase 4 should not start until Q-3 and Q-5 are confirmed, Q-6 scenarios are added, and D-1 and D-2 are confirmed.
