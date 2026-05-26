## 2026-05-25 - Unauthorized Task Mutation
**Vulnerability:** The `/tasks/create` endpoint allowed unauthenticated users to trigger background tasks via POST requests, and `/tasks/worker` accepted requests from any source.
**Learning:** Mutation routes (like task creation) often lack explicit authentication if UI-level visibility (conditional rendering) is the only existing gate.
**Prevention:** Always verify backend session state for any route performing mutations, and use platform-specific headers (like `X-AppEngine-QueueName`) to verify worker request origins.
