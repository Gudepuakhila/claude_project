# 02 Architecture: EPMCDMETST-74029

Based on the approved [requirements](01-requirements.md) and the current implementation in `app/`.

## Architecture overview

The feature is a small Flask application that serves a static browser UI and a JSON search endpoint. The browser owns the selected-filter state and encodes it in the URL query string. The server validates filter values and applies them to the configured property list. The default data source is an in-memory sample dataset; there is no database or external search service in this implementation.

## Components and responsibilities

| Component | Responsibility | Requirement mapping |
|---|---|---|
| `app/server.py` Flask app | Serves the results page and static assets; exposes `GET /api/search`; validates query filters through the filter module; returns JSON results or a 400 error. | FR-1, FR-4, FR-8 |
| `app/static/index.html` | Defines the results page, amenity and type checkbox groups, clear button, live status, no-results message, and results list. | FR-1, FR-2, FR-3, FR-8, FR-9 |
| `app/static/app.js` | Maintains selected values, restores and writes URL query state, synchronizes checkboxes, debounces requests, ignores stale responses, renders results/errors, and clears selections. | FR-4, FR-7, FR-8, FR-9, FR-10, NFR-1, NFR-2 |
| `app/filters.py` | Defines allowed option keys; parses comma-separated parameters; rejects unknown values; applies OR within each group and AND across non-empty groups. | FR-2, FR-3, FR-4, FR-5, FR-6, FR-11 |
| `app/data.py` | Supplies the default in-memory property records with type and amenity tags. `create_app(properties=...)` allows tests or callers to inject another dataset. | FR-4, FR-11; data source for FR-5 and FR-6 |
| `tests/` and `tests/automation_scripts/` | Unit and API tests verify parsing/filter behavior; Playwright tests exercise browser interactions and scenarios. | Verification of FR-1 through FR-11 and NFR-1/NFR-2 |

## Data flow and state

1. The browser requests `/`. Flask serves `app/static/index.html`, which loads the CSS and JavaScript from `/static/`.
2. `app.js` reads `amenities` and `types` from `window.location.search`, initializes checkbox state, and requests `/api/search`.
3. On a checkbox change, JavaScript updates the corresponding `Set`, synchronizes the URL with `history.replaceState`, updates the clear-button visibility, and schedules a request after a 250 ms debounce.
4. The browser sends selected keys as comma-separated query parameters, for example `/api/search?amenities=wifi,breakfast&types=hotel,villa`.
5. Flask parses the parameters. Unknown keys produce HTTP 400 with a JSON error. Valid keys are passed to `apply_filters` with the app's property list.
6. The API returns `{ "count": n, "results": [...] }`. The UI renders the result list, count, and no-results state. Network or response errors are shown in the status text.
7. Each request receives a monotonically increasing ID in the browser. Responses from older requests are ignored so a slower, stale result cannot replace the latest selection.
8. Clear filters empties both sets, updates the URL and checkboxes, and requests the unfiltered list. Reloading the page restores selections from the query string.

## Filter semantics

- No selected values in a group means that group imposes no constraint.
- Multiple amenities use OR: a property matches when it has at least one selected amenity.
- Multiple property types use OR: a property matches when its type is one of the selected types.
- When both groups have selections, both group predicates must match (AND across groups).
- Amenity and type keys are validated against `AMENITY_OPTIONS` and `TYPE_OPTIONS`; unknown keys are rejected rather than ignored.
- Internet is represented by its own `internet` key, and Building by its own `building` type key. These implement the description-level scope while the related Jira questions remain open.

## Technology choices and alternatives

- **Flask** is already used by the app and provides the page routes and JSON endpoint with minimal additional infrastructure. A separate API framework or remote search service would add deployment and integration complexity not required by the story.
- **Static HTML and vanilla JavaScript** keep the UI lightweight and fit the existing app. A frontend framework such as React could help if the page grows, but is unnecessary for the current controls and state.
- **URL query parameters** make selected filters visible, reload-safe, and shareable. A server-side session would hide that state and require session storage; an apply-form submission would require a different interaction flow.
- **In-memory sample data** keeps the feature runnable and testable without a database. Production data should come from the real accommodation source once its schema and mapping are defined (Q-3); adding a database now would be speculative.
- **Playwright with pytest**, plus Flask test-client and unit tests, covers browser behavior and API/filter logic using the repository's existing test stack.

No new runtime dependencies are introduced by this architecture.

## Decisions and open design questions

- D-1: The clear button is visible whenever at least one filter is selected.
- D-2: Filter changes trigger a debounced request after 250 ms; there is no apply button.
- D-3: Each property has a `type` and `amenities` list. The current records are samples, not a production data integration.
- D-4: Internet included remains separate from Free Wi-Fi until Q-5 is answered.
- D-5: Building follows the same OR-within-types behavior as Hotel and Villa; confirm its scope against Q-6.
- Q-1: Confirm whether the clear button visibility rule is intended beyond the no-results case.
- Q-3: Define the production data source and its amenity/type mapping.
- Q-5/Q-6: Confirm Internet and Building scope because they appear in the description but not the Gherkin scenarios.

## Risks and gaps

- The app currently uses sample data; results will not represent live accommodation inventory until integrated with the real data source.
- Query-string values are parsed on page load and rejected by the API when unknown. The UI displays the API error, but the server does not normalize or silently discard invalid values.
- Browser request ordering is protected by a request ID guard; changes to request handling should retain coverage for stale responses.
- Accessibility and browser compatibility targets are not specified in the story and need confirmation before being treated as acceptance criteria.
