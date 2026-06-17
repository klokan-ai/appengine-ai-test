## 2025-05-21 - Securing Task Queues in Flask/GAE
**Vulnerability:** Unauthenticated access to task creation and worker endpoints.
**Learning:** Background worker endpoints (`/tasks/worker`) should be protected by verifying infrastructure-specific headers like `X-AppEngine-QueueName`, as they are typically intended only for internal service-to-service communication.
**Prevention:** Always apply `@login_required` to user-facing mutation endpoints and use header-based verification for internal task handlers.
