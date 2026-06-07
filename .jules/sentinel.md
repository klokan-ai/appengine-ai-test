## 2025-05-22 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and log activity in Datastore.
**Learning:** While the UI conditionally rendered the trigger button only for logged-in users, the backend route lacked a corresponding session check, a common gap in Blueprint-based Flask applications.
**Prevention:** Always use a `@login_required` decorator or similar middleware on any route that performs mutations or accesses user-specific resources, regardless of UI-level visibility.
