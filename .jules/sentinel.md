## 2025-05-22 - Missing Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and potentially incur costs or abuse resources.
**Learning:** Even if the UI hides a button based on authentication status, the underlying backend endpoint must still perform its own session validation.
**Prevention:** Always apply the `login_required` decorator to any endpoint that performs actions on behalf of a user or interacts with infrastructure like Cloud Tasks.
