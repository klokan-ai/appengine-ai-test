## 2025-05-15 - Missing Authentication on Task Creation Endpoint
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and potentially incur costs or perform unauthorized actions.
**Learning:** Blueprint-level routes that perform mutations (like task creation) often lack authentication if UI-level visibility (conditional rendering) is the only existing gate; backend verification of session state is required for each such route.
**Prevention:** Always use a `@login_required` decorator or similar backend check for all endpoints that perform state-changing operations or access sensitive resources.
