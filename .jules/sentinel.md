# Sentinel Security Journal

## 2025-05-15 - Unauthenticated Task Creation and Unprotected Worker Endpoint
**Vulnerability:** The `/tasks/create` endpoint was accessible without authentication, even though it performs state-changing operations (enqueuing Cloud Tasks and logging to Datastore). Additionally, the `/tasks/worker` endpoint was publicly accessible without verifying that the caller was actually the Cloud Tasks service.

**Learning:** Frontend-only access control (like hiding a button in Jinja2) is insufficient. Every state-changing API endpoint must have backend authentication or authorization checks. For internal service-to-service communication like Cloud Tasks workers, platform-specific headers (like `X-AppEngine-QueueName`) should be verified.

**Prevention:** Always use a `login_required` decorator for endpoints that require user context or perform mutations. For background workers, implement source verification by checking for expected headers or using OIDC tokens if possible.
