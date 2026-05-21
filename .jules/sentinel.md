## 2025-05-22 - Authentication Bypass on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and log activity in the Datastore.
**Learning:** Blueprint-level routes that perform mutations (like task creation) often lack authentication if UI-level visibility (conditional rendering) is the only existing gate; backend verification of session state is required for each such route.
**Prevention:** Always verify the presence of an authenticated session (`session.get("user")`) in routes that perform side effects or access sensitive resources.
