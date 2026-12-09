# Phase 0 - Jira User Story: EPMCDMETST-74029

## Summary

Advanced accommodation search filtering by amenities and property type (Free WiFi, Breakfast; Hotel, Villa)

## Metadata

| Field | Value |
|---|---|
| Key | EPMCDMETST-74029 |
| Type | Story |
| Status | Open |
| Priority | Low |
| Assignee | Not Found |
| Reporter | Akhila Gudepu |
| Labels | Not Found |
| Components | Not Found |
| Fix Versions | Not Found |
| Link | https://jiraeu.epam.com/browse/EPMCDMETST-74029 |
| Source | jira |

## Description

h2. User Story

*As a* traveler,
*I want* to filter accommodation search results by amenities (Free Wi-Fi, Internet, Breakfast included) and property type (Hotel, Villa),
*So that* I can quickly find properties that match my preferences.
h2. Background / Context

Travelers often have non-negotiable requirements such as Wi-Fi, Internet and breakfast, and may prefer specific property types. Providing multi-select advanced filters on search results helps them narrow options efficiently and understand when no properties match.
h2. In-scope
 * Accommodation search results page filtering by:
 ** Amenities: Free Wi-Fi, Breakfast, Internet included
 ** Property type: Hotel, Villa, Building
 * Multi-select within and across filter groups
 * Positive and negative scenarios including no-results
 * Clear filters behavior

h2. Out-of-scope
 * Other filters (price, rating, distance, accessibility, cancellation policies)
 * Sorting behavior
 * Saved filters/profile sync
 * Map view behavior

h2. Assumptions
 * Filtering occurs on the search results page.
 * OR logic within a group (Hotel OR Villa; Free Wi-Fi OR Breakfast included).
 * AND logic across groups (Amenities AND Property type when both are selected).
 * Results update when the user changes filters (instant or via apply—observable outcome is that results reflect selected filters).
 * A Clear filters control is available and resets selections and results.

h2. Acceptance Criteria (Gherkin)
{code}
Unable to find source-code formatter for language: gherkin. Available languages are: actionscript, ada, applescript, bash, c, c#, c++, cpp, css, erlang, go, groovy, haskell, html, java, javascript, js, json, lua, none, nyan, objc, perl, php, python, r, rainbow, ruby, scala, sh, sql, swift, visualbasic, xml, yamlFeature: Advanced accommodation search filtering (Amenities and Property Type)

  Background:
    Given the traveler is on the accommodation search results page
    And the results list contains one or more properties

  Scenario: Filter results by amenity - Free WiFi only
    Given no filters are selected
    When the traveler selects the "Free Wi-Fi" amenity filter
    Then only properties that offer "Free Wi-Fi" are shown in the results
    And the "Free Wi-Fi" amenity filter is shown as selected

  Scenario: Filter results by amenity - Breakfast included only
    Given no filters are selected
    When the traveler selects the "Breakfast included" amenity filter
    Then only properties that offer "Breakfast included" are shown in the results
    And the "Breakfast included" amenity filter is shown as selected

  Scenario: Multi-select amenities (OR logic within Amenities group)
    Given no filters are selected
    When the traveler selects the "Free WiFi" amenity filter
    And the traveler selects the "Breakfast included" amenity filter
    Then only properties that offer "Free WiFi" or "Breakfast included" are shown in the results
    And both "Free WiFi" and "Breakfast included" amenity filters are shown as selected

  Scenario: Filter results by property type - Hotel only
    Given no filters are selected
    When the traveler selects the "Hotel" property type filter
    Then only properties with property type "Hotel" are shown in the results
    And the "Hotel" property type filter is shown as selected

  Scenario: Filter results by property type - Villa only
    Given no filters are selected
    When the traveler selects the "Villa" property type filter
    Then only properties with property type "Villa" are shown in the results
    And the "Villa" property type filter is shown as selected

  Scenario: Multi-select property types (OR logic within Property Type group)
    Given no filters are selected
    When the traveler selects the "Hotel" property type filter
    And the traveler selects the "Villa" property type filter
    Then only properties with property type "Hotel" or "Villa" are shown in the results
    And both "Hotel" and "Villa" property type filters are shown as selected

  Scenario: Combine amenities with property type (AND logic across groups)
    Given no filters are selected
    When the traveler selects the "Free WiFi" amenity filter
    And the traveler selects the "Hotel" property type filter
    Then only properties that offer "Free WiFi" and have property type "Hotel" are shown in the results
    And the "Free WiFi" amenity filter is shown as selected
    And the "Hotel" property type filter is shown as selected

  Scenario: Combine multiple amenities with multiple property types (AND across groups, OR within each group)
    Given no filters are selected
    When the traveler selects the "Free WiFi" amenity filter
    And the traveler selects the "Breakfast included" amenity filter
    And the traveler selects the "Hotel" property type filter
    And the traveler selects the "Villa" property type filter
    Then only properties that (offer "Free WiFi" or "Breakfast included") and (have property type "Hotel" or "Villa") are shown in the results
    And all selected filters are shown as selected

  Scenario: No results for selected filters
    Given no filters are selected
    When the traveler selects a combination of filters that matches no properties
    Then a "No results found" message is displayed
    And the results list shows zero properties
    And the selected filters remain shown as selected
    And the traveler is shown a "Clear filters" control

  Scenario: Clear filters after no results
    Given the traveler has selected filters that match no properties
    And a "No results found" message is displayed
    When the traveler clicks "Clear filters"
    Then no filters are selected
    And the results list returns to the unfiltered results for the same search

  Scenario: Deselecting a filter updates results accordingly
    Given the traveler has selected the "Free WiFi" amenity filter
    And only properties offering "Free WiFi" are shown
    When the traveler deselects the "Free WiFi" amenity filter
    Then the results list returns to the unfiltered results for the same search
    And the "Free WiFi" amenity filter is shown as not selected

  Scenario: Selected filters are independent across groups
    Given the traveler has selected the "Free WiFi" amenity filter
    And the traveler has selected the "Villa" property type filter
    When the traveler deselects the "Villa" property type filter
    Then the "Free WiFi" amenity filter remains selected
    And the results list shows only properties that offer "Free WiFi"
{code}

## Acceptance Criteria

Not Found
