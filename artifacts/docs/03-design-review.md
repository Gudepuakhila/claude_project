# 03 Design Review: EPMCDMETST-74029

Reviews the current [architecture](02-architecture.md) against the approved [requirements](01-requirements.md) and implementation.

## Coverage check

| Requirement | Architecture coverage | Review status |
|---|---|---|
| FR-1 Results-page filters | Flask page route and semantic filter controls | Covered |
| FR-2, FR-3 Amenity and type options | HTML controls, JavaScript labels, and server allowlists | Covered; see finding DR-03 about duplicated definitions |
| FR-4 Matching results and selected state | API filtering and client checkbox state | Covered |
| FR-5 OR within each group | `apply_filters` amenity intersection and type membership | Covered |
| FR-6 AND across groups | Both selected group predicates must match | Covered |
| FR-7 Deselect and restore unfiltered results | Client updates URL and requests current state | Covered |
| FR-8 No-results state | API returns an empty result; UI renders message and retains selected state | Covered |
| FR-9 Clear filters | Client clears both groups and requests unfiltered results | Covered |
| FR-10 Independent groups | Separate client sets and server parameters | Covered |
| FR-11 Internet and Building behavior | Allowlisted values and common group rules | Implemented; story-level scope remains unconfirmed (DR-02) |
| NFR-1 Current results after changes | Debounced requests and stale-response guard | Covered by design; retain regression tests |
| NFR-2 Selected state visible | Checkboxes restored from URL state | Covered |

## Findings

### DR-01: Production data source is not integrated

**Severity: High for production; low for the sample/demo application.** `app/data.py` supplies seven in-memory sample properties. The architecture correctly records that the real data source and its amenity/type mapping are unknown (Q-3), but a production search page would otherwise return incomplete or fictitious inventory.

**Recommendation:** Confirm the real inventory source and mapping with its owner before production deployment. Implement a data-provider boundary behind `create_app` and add integration/contract tests for real records. The current injectable property list is a useful test seam; do not add a database until the actual source is selected.

### DR-02: Internet and Building scope is still ambiguous

**Severity: Medium.** Both values are present in the description and implementation, and local manual/automated cases cover them, but neither appears in the Jira Gherkin acceptance scenarios. The implementation therefore encodes a reasonable interpretation that may not be the approved product scope.

**Recommendation:** Ask the product owner to confirm Q-5 and Q-6. If in scope, add explicit acceptance scenarios to Jira and retain TC-18 through TC-21; otherwise remove the unsupported options and revise FR-11 and associated tests.

### DR-03: Filter option definitions can drift

**Severity: Medium.** Keys and labels are represented separately in `app/static/index.html`, `app/static/app.js`, and `app/filters.py`. Adding or renaming an option requires coordinated edits; a mismatch could render a value the API rejects or render an unknown result label.

**Recommendation:** Define one authoritative option registry and use it to render or expose UI options, or add a contract test asserting that HTML values, JavaScript labels, and server allowlists remain consistent. Prefer the contract test if keeping the current static UI.

### DR-04: Supported inventory scale is unspecified

**Severity: Low.** `apply_filters` scans the full in-memory property list on each request, which is appropriate for the included sample data but has no pagination or query/index boundary for a large inventory. The Jira story sets no volume or latency target.

**Recommendation:** Confirm expected result-set size and latency before production integration. If inventory is large, move filtering to the underlying search/data provider and add pagination or bounded results; do not prematurely optimize the sample implementation.

## Resolved or adequately addressed concerns

- The API error contract is defined: unknown keys return HTTP 400 with a JSON error, and the UI presents the message.
- Empty groups impose no constraint; duplicate values are deduplicated by set parsing. Existing API tests cover these parser behaviors.
- The 250 ms debounce and monotonically increasing request ID are documented and covered by the UI stale-response test.
- The clear button is currently shown whenever any filter is selected (D-1), and the UI has a test for its visibility. Product confirmation of Q-1 is still useful but does not block the current implementation.
- Internet and Building have local manual and automation coverage, although the Jira acceptance criteria should be clarified as described in DR-02.

## Verdict

The architecture covers FR-1 through FR-10 and both NFRs for the current sample application. The main production readiness gap is the real data source (DR-01); product scope for Internet and Building should also be confirmed (DR-02). The remaining findings are maintainability and scale considerations and do not invalidate the current filter behavior.
