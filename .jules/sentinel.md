## 2026-04-04 - CSRF and Unauthorized Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible via POST by any user (unauthenticated) and lacked CSRF protection.
**Learning:** Background task generation in Cloud Task architectures must be protected at the initiation point (the web form/API) even if the worker itself is secured, to prevent resource abuse and unauthorized activity.
**Prevention:** Always require an authenticated session for user-initiated background tasks and use global CSRF protection (e.g., Flask-WTF) for all state-changing POST requests.
