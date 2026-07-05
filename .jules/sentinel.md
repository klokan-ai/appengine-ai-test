## 2026-06-17 - [Broken Authentication on Task Creation]
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and log activity to Datastore.
**Learning:** Mutation endpoints must have backend session verification even if the UI conditionally hides the trigger elements.
**Prevention:** Always apply authentication decorators to all endpoints that perform actions or access sensitive data, rather than relying on frontend logic alone.
