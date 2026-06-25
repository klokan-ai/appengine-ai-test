## 2025-05-14 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, even though the UI conditionally hid the trigger button.
**Learning:** Frontend UI visibility logic does not replace backend authorization. Mutation endpoints must always verify the session or provide an auth token.
**Prevention:** Use a `@login_required` decorator on all endpoints that perform actions on behalf of a user or modify system state.

## 2025-05-14 - Unprotected Internal Worker Endpoint
**Vulnerability:** The `/tasks/worker` endpoint was publicly accessible, allowing anyone to trigger background processing logic by sending a POST request.
**Learning:** Background worker endpoints intended for Cloud Tasks are still reachable via public URLs. GAE strips internal headers like `X-AppEngine-QueueName` from external requests but preserves them for internal ones.
**Prevention:** Always verify the presence of `X-AppEngine-QueueName` (for Cloud Tasks on GAE) to ensure the request originated from the internal task queue service.
