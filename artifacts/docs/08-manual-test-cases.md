# 08 Manual Test Cases: EPMCDMETST-74029

Traced to the story's Gherkin scenarios and requirements FR-1 through FR-11 and NFR-1 through NFR-2 in [01-requirements.md](01-requirements.md). Internet included and Building cases are conditional because Q-5 and Q-6 remain open; their inclusion here does not resolve product scope.

Excel execution workbook: [Manual_Test_Cases.xlsx](../../manual_test_cases/Manual_Test_Cases.xlsx).

Preconditions for all cases: the traveler is on the accommodation search results page and the results list contains at least one property.

| ID | Scenario | Steps | Expected result | Requirement |
|---|---|---|---|---|
| TC-01 | Filter by amenity: Free WiFi only | 1. Make sure no filters are selected. 2. Confirm both filter groups are visible. 3. Select "Free WiFi". | Both filter groups are visible. Only properties offering Free WiFi are shown. "Free WiFi" shows as selected. | FR-1, FR-2, FR-4 |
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
| TC-13 | Clear filters visibility (decision D-1) | 1. Select any one filter. 2. Deselect it. 3. Select a filter again. | "Clear filters" is visible whenever at least one filter is selected, and hidden when none is selected. | FR-9, D-1 |

## Additional cases from the design

| ID | Scenario | Steps | Expected result | Requirement |
|---|---|---|---|---|
| TC-14 | Rapid filter changes show the latest state | 1. Quickly select and deselect several filters. 2. Wait for results to settle. | Results match the final selection only. No older result replaces newer results. | NFR-1 |
| TC-15 | Filter state survives reload | 1. Select "Hotel" and "Free WiFi". 2. Reload the page. | The same filters are selected and the results match them. | NFR-2, D-2 |
| TC-16 | Network failure | 1. Stop the server. 2. Change a filter. | "Could not load results" message is shown. | F-1 fix |
| TC-17 | Results update instantly | 1. Select a filter. | Results update after a short pause (about 250 ms), with no apply button. | NFR-1, D-2 |
| TC-18 | Internet included only (positive) | 1. Make sure no filters are selected. 2. Select "Internet included". | Only properties with internet included are shown (Riverside Apartments). "Internet included" shows as selected. | FR-2, FR-4 |
| TC-19 | Building only (positive) | 1. Make sure no filters are selected. 2. Select "Building". | Only Building properties are shown (Riverside Apartments). "Building" shows as selected. | FR-3, FR-4 |
| TC-20 | Internet included AND Building (positive) | 1. Select "Internet included". 2. Select "Building". | Only properties with internet included AND type Building are shown (Riverside Apartments). Both show as selected. | FR-5, FR-6 |
| TC-21 | Amenity and type with no matching property (negative) | 1. Select "Free WiFi". 2. Select "Building". | "No results found" is shown. Results list is empty. | FR-6, FR-8 |
| TC-22 | Unknown filter value in URL (negative) | 1. Open the search page with `?amenities=pool`. 2. Confirm no invalid checkbox is selected and the filter controls remain available. 3. Click "Clear filters". | The API returns 400 with an error message. No stale list is presented for the invalid selection. Controls remain usable; clearing filters restores the full list. | FR-1, FR-2, NFR-2 |
| TC-23 | Case-variant filter value in URL (negative) | 1. Open the search page with `?amenities=WiFi`. | Value is rejected with 400, the same as an unknown value. | FR-2 |
| TC-24 | Duplicate filter value in URL (boundary) | 1. Open the search page with `?amenities=wifi,wifi`. | Results match TC-01 (Free WiFi only). | FR-5 |
| TC-25 | Empty filter value in URL (boundary) | 1. Open the search page with `?amenities=`. | No amenity constraint is applied. All properties are shown. | FR-4 |
| TC-26 | All amenities and all types selected (boundary) | 1. Select all three amenities. 2. Select all three types. | Only properties with at least one of the three amenities are shown: Harbour Hotel, Hillside Villa, Old Town Inn, Riverside Apartments, Seaside Villa. Central Lodge and Lakeview Retreat (no amenities) are not shown. | FR-5, FR-6 |
| TC-27 | Unknown property type in URL (negative) | 1. Open the search page with `?types=cabin`. 2. Confirm no property type checkbox is selected for the invalid value. 3. Clear filters. | The API rejects the unknown type with HTTP 400 and an error. The page remains usable and clearing filters restores the full list. | FR-3 |
| TC-28 | Multiple amenities must not be treated as AND (negative) | 1. Select "Free WiFi" and "Breakfast included". 2. Check properties that offer only one of the selected amenities. | The result list includes properties matching either amenity, including Seaside Villa and Old Town Inn. A property must not need both amenities to match. | FR-5 |
| TC-29 | Deselecting one group preserves the other group (negative) | 1. Select "Free WiFi" and "Hotel". 2. Deselect "Free WiFi". | The Hotel selection remains checked and results contain only Hotel properties; removing one group's selection does not clear or bypass the other group. | FR-7, FR-10 |
| TC-30 | Matching results do not show a no-results state (negative) | 1. Make sure no filters are selected. 2. Select "Hotel". | At least one matching property is shown. "No results found" remains hidden and the result count is not zero. | FR-4, FR-8 |
| TC-31 | Clear filters is unavailable when no filters are selected (negative) | 1. Open the search page with no filters selected. 2. Confirm the unfiltered results are visible. | "Clear filters" is hidden or disabled; the unfiltered results remain unchanged and no filter is implicitly applied. | FR-9, D-1 |
| TC-32 | Response arriving during debounce cannot replace current state (negative regression) | 1. Use a network proxy or browser route to hold a response for the current filter selection. 2. Change a filter. 3. Release the held response before the 250 ms debounce expires. 4. Wait for the request for the new selection to finish. | The old response is not rendered as current after the selection changes. The final results and selected controls match the latest selection. | FR-4, NFR-1; code-review F-1 |
| TC-33 | Failed search does not present prior results as current (negative regression) | 1. Complete a successful filtered search and note its results. 2. Cause the next search request to fail. | An error is shown, and the previous list is cleared or clearly marked stale; it is not presented as matching the new selection. | FR-4, NFR-1; code-review F-2 |
| TC-34 | Internet included combined with a non-matching type (conditional negative) | 1. Select "Internet included". 2. Select "Hotel". | No properties are shown, "No results found" is shown, and both selected values remain selected. This case is applicable only if Internet included and Building are confirmed in scope. | FR-6, FR-8, FR-11 |

## Positive and negative requirement coverage

| Requirement | Positive case(s) | Negative case(s) |
|---|---|---|
| FR-1 | TC-01 | TC-22 |
| FR-2 | TC-01, TC-02 | TC-22, TC-23 |
| FR-3 | TC-04, TC-05 | TC-27 |
| FR-4 | TC-01, TC-04 | TC-21, TC-30, TC-32, TC-33 |
| FR-5 | TC-03, TC-06, TC-08 | TC-28 |
| FR-6 | TC-07, TC-08 | TC-21, TC-34 |
| FR-7 | TC-11 | TC-29 |
| FR-8 | TC-09 | TC-30, TC-34 |
| FR-9 | TC-10, TC-13 | TC-31 |
| FR-10 | TC-12 | TC-29 |
| FR-11 (conditional scope) | TC-18, TC-19, TC-20 | TC-34 |
| NFR-1 | TC-14, TC-17 | TC-32, TC-33 |
| NFR-2 | TC-15 | TC-22, TC-27 |

## Execution notes

- Record the actual result, pass or fail, and the tester name for each case.
- Automate the functional/browser and API cases in Phase 9 where appropriate. TC-32 and TC-33 are regression checks for code-review findings F-1 and F-2; both passed after the phase-10 follow-up fixes.
- TC-24 expected result is from the parser's set handling and is not yet verified in the UI; confirm during execution.
- Do not mark the conditional Internet included and Building cases as product-approved until Q-5 and Q-6 are answered.
