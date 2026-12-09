# 01 Requirements: EPMCDMETST-74029

Source: [EPMCDMETST-74029](https://jiraeu.epam.com/browse/EPMCDMETST-74029), approved in Phase 0.

## Summary

Traveler can filter accommodation search results by amenities (Free Wi-Fi, Breakfast included, Internet included) and property type (Hotel, Villa, Building). Filters are multi-select and combine as described below.

## Functional requirements

- FR-1: Filters appear on the accommodation search results page.
- FR-2: Amenity group offers "Free Wi-Fi", "Breakfast included", and "Internet included".
- FR-3: Property type group offers "Hotel", "Villa", and "Building".
- FR-4: Selecting one or more filters shows only matching properties.
- FR-5: Within a group, logic is OR (Hotel OR Villa OR Building; Free Wi-Fi OR Breakfast included OR Internet included).
- FR-6: Across groups, logic is AND (amenity AND property type).
- FR-7: Deselecting a filter updates results; with no filters, the unfiltered results for the same search are shown.
- FR-8: When no properties match, show a "No results found" message, keep the selected filters shown, and show a "Clear filters" control.
- FR-9: "Clear filters" resets all selections and restores unfiltered results for the same search.
- FR-10: Filter groups are independent: deselecting one group's filter does not change the other group's selections.
- FR-11: Selecting "Internet included" or "Building" applies the same filtering rules as the other options (FR-4 to FR-6).

## Non-functional requirements

- NFR-1: Results reflect the selected filters after each change (instant or via apply; observable outcome is what matters).
- NFR-2: Selected filter state is visible to the traveler at all times on the results page.

## Out of scope

- Price, rating, distance, accessibility, cancellation filters
- Sorting behavior
- Saved filters or profile sync
- Map view behavior

## Assumptions

- Filtering happens on the search results page only.
- Logic rules in FR-5 and FR-6 are as stated in the story.
- Exact UI controls (checkbox, chip, apply button) are not specified; the story only fixes observable outcomes.

## Open questions

- Q-1: Does "Clear filters" appear only after no results, or whenever any filter is selected? The story requires it in the no-results case (scenario "No results for selected filters") and implies it exists generally ("A Clear filters control is available"). Confirm.
- Q-2: Is the filter change applied instantly or via an explicit apply action? The story allows either.
- Q-3: How are property types and amenities tagged on each property in the data source? Not stated in the story.
- Q-4: Is the story's acceptance criteria field empty in Jira (reported as "Not Found")? Criteria exist only in the description, so the description is treated as the source of truth.
- Q-5: Is "Internet included" a separate amenity from "Free Wi-Fi", or the same filter under another name? The Gherkin scenarios do not cover it.
- Q-6: The Gherkin scenarios cover only Hotel and Villa. Should "Building" get its own scenarios? The Jira summary still lists the old options (Free WiFi, Breakfast; Hotel, Villa), so the title needs updating.

## Traceability to acceptance criteria

| Story scenario | Requirement |
|---|---|
| Free WiFi only / Breakfast included only | FR-2, FR-4 |
| Multi-select amenities (OR) | FR-5 |
| Hotel only / Villa only | FR-3, FR-4 |
| Multi-select property types (OR) | FR-5 |
| Amenity AND property type | FR-6 |
| Multiple amenities with multiple types | FR-5, FR-6 |
| No results for selected filters | FR-8 |
| Clear filters after no results | FR-9 |
| Deselecting a filter updates results | FR-7 |
| Selected filters independent across groups | FR-10 |
| Internet included and Building (description only, no scenario) | FR-2, FR-3, FR-5, FR-11 |
