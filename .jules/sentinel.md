## 2025-05-15 - Missing Authentication on Task Creation Endpoint
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger background tasks and log mock activity in Datastore.
**Learning:** In Flask applications with multiple blueprints, it's easy to overlook authentication checks on specific routes, especially those that interact with background services like Cloud Tasks.
**Prevention:** Use a decorator or a `before_request` hook to enforce authentication across all sensitive blueprints, or strictly verify session state at the beginning of each mutation-performing route.
