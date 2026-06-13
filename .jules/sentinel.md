## 2025-05-14 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and potentially incur costs or manipulate Datastore logs.
**Learning:** Blueprint-level routes that perform mutations often lack authentication if UI-level visibility (conditional rendering) is the only existing gate; backend verification of session state is required for each such route.
**Prevention:** Use a dedicated `@login_required` decorator for all routes requiring authentication, and ensure security tests cover anonymous access attempts.
