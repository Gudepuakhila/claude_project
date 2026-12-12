# 06 Code Review: EPMCDMETST-74029

Reviewed against the approved [implementation plan](04-impl-plan.md) and current [implementation summary](05-implementation-summary.md).

## Review scope

Phase 5 made no application-source changes. The test files were previously moved under `tests/automation_scripts/`; they still collect and run. The configured comparison command `git diff main -- app tests` could not run because this checkout has no `main` ref (`fatal: bad revision 'main'`). The active branch is `feature/story-EPMCDMETST-74029-filters`; review findings below are against the current implementation, not a phase-5 source diff.

## Checklist

| Check | Result | Notes |
|---|---|---|
| OR within each filter group and AND across groups | Pass | Implemented by `app/filters.py`; unit and API coverage exists. |
| Unknown filter values | Pass | API returns HTTP 400 with a JSON error; parser tests cover unknown and case-variant values. |
| Output handling | Pass | Property values are rendered with `textContent`, avoiding HTML interpretation. |
| Test coverage | Partial | 57 tests pass, but two browser state edge cases below are not asserted. |
| Phase-5 application changes | None | Phase 5 documented blockers and ran the existing regression suite; no app or test source was changed. |

## Findings

### F-1: Superseded response can render during the debounce window (resolved)

**Severity: Medium**

In [app.js](../../app/static/app.js#L56), `latestRequestId` increments when `fetchResults()` starts. A filter change schedules that call 250 ms later in [app.js](../../app/static/app.js#L76), but does not invalidate an already-running request immediately. If the previous request resolves during that debounce interval, its ID still matches and it can render results for the old selection. The existing stale-response test in [test_ui.py](../../tests/automation_scripts/test_ui.py#L159) releases the old response after the newer request has started, so it does not cover this timing window.

**Resolution:** `scheduleUpdate()` now invalidates outstanding request IDs immediately when a selection changes. TC-32 reproduces the debounce timing and passes.

### F-2: Failed request leaves results from the previous filter visible (resolved)

**Severity: Medium**

The non-OK and network-error branches in [app.js](../../app/static/app.js#L66) and [app.js](../../app/static/app.js#L71) update the status text but leave the previous result list and no-results state untouched. After a successful search, changing filters during a network/server failure can therefore display results that do not match the current URL selection alongside an error. [test_ui.py](../../tests/automation_scripts/test_ui.py#L192) and [test_ui_scenarios.py](../../tests/automation_scripts/test_ui_scenarios.py#L101) assert the error text but not the result-list state.

**Resolution:** Failed HTTP and network responses now clear the rendered result list and hide the no-results state while presenting the error. TC-33 verifies that prior results are not shown as current and passes.

### F-3: Debug server is enabled by the module entry point

**Severity: Low**

[server.py](../../app/server.py) starts Flask with `debug=True` when run directly. This is acceptable for local development but must not be used as the deployment command for a shared or production environment.

**Suggested fix:** Keep the debug entry point development-only and document/use a production WSGI server for deployment.

### F-4: Production inventory is still sample data

**Severity: Informational for this phase; production readiness blocker**

[data.py](../../app/data.py) supplies sample properties. This is already tracked as T2/T4 in the plan and as DR-01 in the design review; no production provider can be reviewed until the source contract is approved.

**Suggested fix:** Resolve the data-owner dependency and add integration tests before production deployment. Do not select a database speculatively.

### F-5: Filter option definitions can drift across layers

**Severity: Low**

Option keys and labels are repeated in [index.html](../../app/static/index.html), [app.js](../../app/static/app.js#L3), and [filters.py](../../app/filters.py#L4). A future partial update could expose a value in the UI that the API rejects or render an unknown label.

**Suggested fix:** Add the cross-layer consistency test from T3 after T1 confirms the option set, or render the UI from one authoritative registry.

## Verification

- Command: `.venv\\Scripts\\python.exe -m pytest -q -ra`
- Phase-6 result: 57 passed, 0 failed.
- Phase-10 follow-up: 65 passed, 0 failed, 1 warning after resolving F-1 and F-2.
- Warning: One `PytestRemovedIn10Warning` from pytest-playwright about a session-scoped fixture defined as an instance method.

## Verdict

F-1 and F-2 were resolved in the phase-10 follow-up and verified by TC-32/TC-33. Production data and filter-option consistency remain tracked follow-ups. No application source changed in phase 5; the follow-up fixes were made during phase 10.
