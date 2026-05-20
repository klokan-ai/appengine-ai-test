# Sentinel Journal

## 2026-05-20 - Missing Backend Authentication on Protected UI Actions
**Vulnerability:** The `/tasks/create` endpoint lacked backend authentication, relying solely on frontend conditional rendering to "protect" the action.
**Learning:** In this architecture, Blueprint routes are accessible directly regardless of whether they are linked in the UI. Always verify session state on any route that performs mutations or accesses sensitive services like Cloud Tasks.
**Prevention:** Implement a decorator or explicit session check at the start of every route that isn't explicitly public.
