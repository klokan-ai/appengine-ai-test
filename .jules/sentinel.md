## 2025-05-14 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint lacked backend authentication, allowing unauthenticated users to trigger Cloud Tasks and Datastore writes.
**Learning:** UI-level conditional rendering (hiding buttons) is not a substitute for backend access control. Developers might assume that if a button is hidden, the endpoint is safe.
**Prevention:** Always implement session-based or token-based authentication checks at the beginning of every route that performs data mutations or triggers external services.
