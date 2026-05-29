## 2026-05-25 - Task Endpoint Security
**Vulnerability:** The `/tasks/create` endpoint lacked authentication, and `/tasks/worker` lacked origin verification.
**Learning:** Blueprint-level routes that perform mutations (like task creation) often lack authentication if UI-level visibility (conditional rendering) is the only existing gate; backend verification of session state is required for each such route. For Cloud Tasks workers, verifying the `X-AppEngine-QueueName` header is a standard way to ensure requests originate from the internal Google infrastructure.
**Prevention:** Always verify authentication in the backend for every route that modifies state or triggers expensive operations, regardless of frontend visibility. Use platform-specific headers to verify internal service calls.
