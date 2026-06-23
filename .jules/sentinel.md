## 2025-05-15 - Secured Task Endpoints
**Vulnerability:** Unauthenticated access to task creation and worker endpoints.
**Learning:** Background worker endpoints (like `/tasks/worker`) must verify they are called by the internal infrastructure (e.g., checking `X-AppEngine-QueueName`). Mutation endpoints (like `/tasks/create`) must always have backend session verification even if the UI hides the triggers.
**Prevention:** Always use `@login_required` decorators on mutation routes and implement header verification for internal-only endpoints.
