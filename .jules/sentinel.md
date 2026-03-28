## 2026-03-28 - Unauthorized Task Creation Fixed
**Vulnerability:** The `/tasks/create` endpoint was accessible to any unauthenticated user, allowing potential abuse of the Cloud Tasks queue.
**Learning:** Even internal-facing utility endpoints that trigger background jobs must have authentication checks to prevent unauthorized usage and potential cost/performance impact.
**Prevention:** Always verify the user's session or API key before allowing them to trigger actions that consume resources, such as creating background tasks.
