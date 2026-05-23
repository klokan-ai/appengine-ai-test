## 2026-05-20 - Unauthenticated Task Creation Endpoint
**Vulnerability:** The `/tasks/create` endpoint was accessible via POST request without any session validation, even though the UI hid the button for unauthenticated users.
**Learning:** Blueprint-level routes that perform mutations often lack authentication if UI-level visibility (conditional rendering) is the only existing gate.
**Prevention:** Always implement backend verification of session state for every route that performs an action, regardless of frontend visibility.

## 2026-05-20 - Unprotected Background Worker Endpoint
**Vulnerability:** The `/tasks/worker` endpoint was publicly accessible and could be triggered by anyone, potentially leading to unauthorized Datastore writes or DoS.
**Learning:** Background worker endpoints in GAE/Cloud Tasks environments require explicit verification of internal headers (like `X-AppEngine-QueueName`) to ensure they only accept requests from the internal task queue.
**Prevention:** Use standard GAE header verification for all internal worker routes to prevent external exposure.
