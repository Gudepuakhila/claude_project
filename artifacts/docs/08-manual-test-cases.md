# 08 Manual Test Cases: EPMCDMETST-74029

Traced to the Gherkin scenarios in the story, plus Internet included and Building (Q-6, see [01-requirements.md](01-requirements.md), traceability table).

Preconditions for all cases: the traveler is on the accommodation search results page and the results list contains at least one property.

| ID | Scenario | Steps | Expected result | Requirement |
|---|---|---|---|---|
| TC-01 | Filter by amenity: Free WiFi only | 1. Make sure no filters are selected. 2. Select "Free WiFi". | Only properties offering Free WiFi are shown. "Free WiFi" shows as selected. | FR-2, FR-4 |
| TC-02 | Filter by amenity: Breakfast included only | 1. Make sure no filters are selected. 2. Select "Breakfast included". | Only properties offering breakfast are shown. "Breakfast included" shows as selected. | FR-2, FR-4 |
| TC-03 | Multi-select amenities (OR) | 1. Select "Free WiFi". 2. Select "Breakfast included". | Properties offering Free WiFi OR breakfast are shown. Both show as selected. | FR-5 |
| TC-04 | Filter by property type: Hotel only | 1. Make sure no filters are selected. 2. Select "Hotel". | Only Hotel properties are shown. "Hotel" shows as selected. | FR-3, FR-4 |
| TC-05 | Filter by property type: Villa only | 1. Make sure no filters are selected. 2. Select "Villa". | Only Villa properties are shown. "Villa" shows as selected. | FR-3, FR-4 |
| TC-06 | Multi-select property types (OR) | 1. Select "Hotel". 2. Select "Villa". | Hotel OR Villa properties are shown. Both show as selected. | FR-5 |
| TC-07 | Amenity AND property type | 1. Select "Free WiFi". 2. Select "Hotel". | Only properties with Free WiFi AND type Hotel are shown. Both show as selected. | FR-6 |
| TC-08 | Multiple amenities with multiple types | 1. Select "Free WiFi". 2. Select "Breakfast included". 3. Select "Hotel". 4. Select "Villa". | Only properties that (offer Free WiFi OR breakfast) AND (are Hotel OR Villa) are shown. All four show as selected. | FR-5, FR-6 |
| TC-09 | No results for selected filters | 1. Select a combination that matches no property. | "No results found" is shown. Results list is empty. Selected filters stay selected. "Clear filters" is visible. | FR-8 |
| TC-10 | Clear filters after no results | 1. Reach the state in TC-09. 2. Click "Clear filters". | No filters are selected. Results return to the unfiltered list for the same search. | FR-9 |
| TC-11 | Deselecting a filter updates results | 1. Select "Free WiFi". 2. Deselect "Free WiFi". | Results return to the unfiltered list for the same search. "Free WiFi" shows as not selected. | FR-7 |
| TC-12 | Filter groups are independent | 1. Select "Free WiFi". 2. Select "Villa". 3. Deselect "Villa". | "Free WiFi" stays selected. Results show only properties offering Free WiFi. | FR-10 |
| TC-13 | Clear filters visibility (decision D-1) | 1. Select any one filter. 2. Deselect it. 3. Select a filter again. | "Clear filters" is visible whenever at least one filter is selected, and hidden when none is selected. | D-1 |

## Additional cases from the design

| ID | Scenario | Steps | Expected result | Requirement |
|---|---|---|---|---|
| TC-14 | Rapid filter changes show the latest state | 1. Quickly select and deselect several filters. 2. Wait for results to settle. | Results match the final selection only. No older result replaces newer results. | Stale-response guard (T6) |
| TC-15 | Filter state survives reload | 1. Select "Hotel" and "Free WiFi". 2. Reload the page. | The same filters are selected and the results match them. | NFR-2, D-2 |
| TC-16 | Network failure | 1. Stop the server. 2. Change a filter. | "Could not load results" message is shown. | F-1 fix |
| TC-17 | Results update instantly | 1. Select a filter. | Results update after a short pause (about 250 ms), with no apply button. | NFR-1, D-2 |
| TC-18 | Internet included only (positive) | 1. Make sure no filters are selected. 2. Select "Internet included". | Only properties with internet included are shown (Riverside Apartments). "Internet included" shows as selected. | FR-2, FR-4 |
| TC-19 | Building only (positive) | 1. Make sure no filters are selected. 2. Select "Building". | Only Building properties are shown (Riverside Apartments). "Building" shows as selected. | FR-3, FR-4 |
| TC-20 | Internet included AND Building (positive) | 1. Select "Internet included". 2. Select "Building". | Only properties with internet included AND type Building are shown (Riverside Apartments). Both show as selected. | FR-5, FR-6 |
| TC-21 | Amenity and type with no matching property (negative) | 1. Select "Free WiFi". 2. Select "Building". | "No results found" is shown. Results list is empty. | FR-6, FR-8 |
| TC-22 | Unknown filter value in URL (negative) | 1. Open the search page with `?amenities=pool`. | The API returns 400 with an error message. The page does not show a stale list. Clear filters restores the full list. | FR-2 |
| TC-23 | Case-variant filter value in URL (negative) | 1. Open the search page with `?amenities=WiFi`. | Value is rejected with 400, the same as an unknown value. | FR-2 |
| TC-24 | Duplicate filter value in URL (boundary) | 1. Open the search page with `?amenities=wifi,wifi`. | Results match TC-01 (Free WiFi only). | FR-5 |
| TC-25 | Empty filter value in URL (boundary) | 1. Open the search page with `?amenities=`. | No amenity constraint is applied. All properties are shown. | FR-4 |
| TC-26 | All amenities and all types selected (boundary) | 1. Select all three amenities. 2. Select all three types. | Only properties with at least one of the three amenities are shown: Harbour Hotel, Hillside Villa, Old Town Inn, Riverside Apartments, Seaside Villa. Central Lodge and Lakeview Retreat (no amenities) are not shown. | FR-5, FR-6 |

## Execution notes

- Record the actual result, pass or fail, and the tester name for each case.
- Automate TC-01 to TC-13 and TC-18 to TC-20 in Phase 9 with Playwright. TC-21 to TC-26 are API or URL checks and can be automated with pytest.
- TC-24 expected result is from the parser's set handling and is not yet verified in the UI; confirm during execution.
