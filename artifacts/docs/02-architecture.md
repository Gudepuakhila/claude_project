# 02 Architecture: EPMCDMETST-74029

Based on [01-requirements.md](01-requirements.md). The story does not describe an existing system, so this design is a proposal and assumes a web search results page backed by a search API.

## Components

- **Search results page (UI):** renders the results list, the filter panel (Amenities group with Free Wi-Fi, Breakfast included, Internet included; Property Type group with Hotel, Villa, Building), the selected-filter state, the "No results found" message, and the "Clear filters" control. Covers FR-1 to FR-3, FR-7 to FR-11.
- **Filter state store (client):** holds selections per group. Enforces OR within a group and keeps groups independent (FR-5, FR-10). Single source of truth for the UI.
- **Search API (server):** accepts the search query plus filter parameters and returns matching properties. Applies the AND-across-groups rule (FR-6) and the OR-within-group rule (FR-5).
- **Property data source:** stores each property's amenities and property type. Open question Q-3 in the requirements applies here.

## Technology choices (proposed)

- Client: keep the existing results page framework. Filter state lives in the URL query string so results are shareable and reload-safe.
- API: a single search endpoint with filter parameters, for example `amenities=wifi,breakfast,internet&types=hotel,villa,building`. Parameter values are provisional until Q-5 is answered.
- Query logic: `(amenity IN selected) AND (type IN selected)`, with an empty group meaning "no constraint on that group".
- Testing: Playwright + Python for the UI scenarios, and API tests for the filter logic.

## Data flow

1. Traveler opens the results page for a search. The client calls the search API with no filters and renders the unfiltered list.
2. Traveler selects or deselects a filter. The filter state store updates and the client requests results with the new filter parameters.
3. Search API returns matching properties. The client renders them.
4. If the result set is empty, the client shows "No results found", keeps the selected filters visible, and shows "Clear filters".
5. "Clear filters" empties the filter state and requests the unfiltered results for the same search.

## Filter rules

| Selection | Result |
|---|---|
| No filters | All properties for the search |
| Free Wi-Fi only | Properties with Free Wi-Fi |
| Free Wi-Fi + Breakfast included | Free Wi-Fi OR Breakfast included |
| Internet included + Free Wi-Fi | Internet included OR Free Wi-Fi (pending Q-5) |
| Hotel + Villa + Building | Hotel OR Villa OR Building |
| Free Wi-Fi + Hotel | Free Wi-Fi AND Hotel |
| (Free Wi-Fi OR Breakfast included) + (Hotel OR Villa OR Building) | Both group rules applied together |

## Non-functional design notes

- Results must reflect selected filters after each change (NFR-1). Use a debounced request or an apply step; Q-2 remains open.
- Filter state must stay visible on the results page at all times (NFR-2).
- Filter parameters are validated server-side. Unknown values are rejected, not ignored.

## Decisions

- D-1 (Q-1): "Clear filters" is visible whenever any filter is selected.
- D-2 (Q-2): Filter changes apply instantly with a debounced request.
- D-3 (Q-3): Each property has amenity and property-type tags in the data source.
- D-4 (Q-5, open): "Internet included" is treated as a separate amenity tag until the human confirms otherwise.
- D-5 (Q-6, open): "Building" uses the same OR rule as Hotel and Villa; no separate scenarios are designed yet.

## Risks and gaps

- Out-of-order responses from rapid filter changes must be ignored by the client.
- Out-of-scope filters and sorting must not change the filter parameter contract, so the parameter format should be extensible.
- The Jira title still lists the old options. This does not affect the design but should be corrected in Jira.
