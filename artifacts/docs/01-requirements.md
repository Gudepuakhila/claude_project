# 01 Requirements: EPMCDMETST-74029

Source: [Jira story](00-jira-story.md), approved in Phase 0.

## Summary

Travelers can filter accommodation search results by amenities and property type. Multiple filters may be selected within and across groups. The story specifies OR logic within a group and AND logic between groups.

## Functional requirements

- FR-1: Show amenity and property-type filters on the accommodation search results page. Trace: Gherkin background and all filter scenarios.
- FR-2: Provide Free Wi-Fi, Breakfast included, and Internet included amenity options. Trace: Gherkin scenarios for Free Wi-Fi and Breakfast; Internet included is specified in the story description only.
- FR-3: Provide Hotel, Villa, and Building property-type options. Trace: Gherkin scenarios for Hotel and Villa; Building is specified in the story description only.
- FR-4: Selecting a filter limits results to matching properties and indicates the selected filter. Trace: single-filter scenarios.
- FR-5: Apply OR logic to selected values within the same group. Trace: multi-select amenities and multi-select property types scenarios.
- FR-6: Apply AND logic between groups when both amenities and property types are selected. Trace: combined-filter scenarios.
- FR-7: Deselecting a filter updates results; when no filters remain, restore the unfiltered results for the same search. Trace: deselecting a filter scenario.
- FR-8: If no properties match, show a "No results found" message, show zero results, preserve the selected filters, and provide a "Clear filters" control. Trace: no-results scenario.
- FR-9: "Clear filters" removes all selections and restores the unfiltered results for the same search. Trace: clear-filters scenario.
- FR-10: The amenity and property-type groups maintain independent selections. Changing a selection in one group must not change selections in the other group. Trace: independent-groups scenario.
- FR-11: Internet included and Building, if confirmed in scope, follow the same selection and filtering rules as the other values. Trace: story description; not covered by the Gherkin scenarios.

## Non-functional requirements

- NFR-1: Results must reflect the current selected filters after a change. The story allows either immediate updates or an explicit apply action; no response-time target is specified.
- NFR-2: The selected filter state must remain visible to the traveler on the results page.

The story does not specify measurable performance, accessibility, security, or compatibility requirements. These remain unspecified rather than assumed.

## Out of scope

- Price, rating, distance, accessibility, and cancellation filters
- Sorting behavior
- Saved filters or profile synchronization
- Map view behavior

## Assumptions

- Filtering occurs on the accommodation search results page.
- OR applies within each group; AND applies between groups.
- The listed observable outcomes matter, but the control type (for example, checkbox or chip) is not prescribed.
- The Gherkin scenarios embedded in the Jira description are the acceptance-criteria source because the separate Jira acceptance-criteria field is reported as "Not Found".

## Open questions

- Q-1: Should "Clear filters" be visible whenever any filter is selected, or only in the no-results state? The story explicitly requires it for no results and says the control is available generally.
- Q-2: Should filtering update immediately or require an apply action? The story allows either behavior.
- Q-3: What source-data values identify each amenity and property type? The story does not define the data mapping.
- Q-4: Can the Jira acceptance-criteria field be populated? It is currently "Not Found"; this document uses the Gherkin scenarios in the description.
- Q-5: Is Internet included distinct from Free Wi-Fi? It appears in the description but has no Gherkin scenario.
- Q-6: Is Building definitively in scope? It appears in the description but not in the Gherkin scenarios, and the Jira summary still lists only Hotel and Villa.

## Traceability

| Story scenario or description | Requirement |
|---|---|
| Results-page background and filter scenarios | FR-1 |
| Free Wi-Fi and Breakfast included only | FR-2, FR-4 |
| Multi-select amenities (OR) | FR-5 |
| Hotel only and Villa only | FR-3, FR-4 |
| Multi-select property types (OR) | FR-5 |
| Amenity and property type combined | FR-6 |
| Multiple amenities and multiple types | FR-5, FR-6 |
| No results for selected filters | FR-8 |
| Clear filters after no results | FR-9 |
| Deselecting a filter updates results | FR-7 |
| Filter groups are independent | FR-10 |
| Internet included and Building (description only) | FR-2, FR-3, FR-11 |
