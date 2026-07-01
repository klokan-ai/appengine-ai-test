## 2025-05-14 - [Broken Authentication on Task Creation]
**Vulnerability:** The `/tasks/create` endpoint was accessible without authentication, allowing any visitor to trigger background tasks and log them to Datastore.
**Learning:** Mutation endpoints (like task creation) must have backend session verification even if the UI conditionally hides the trigger elements.
**Prevention:** Use a `login_required` decorator on all endpoints that perform actions on behalf of a user or modify system state.
