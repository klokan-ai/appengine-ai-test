## 2025-05-14 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible via POST without any authentication, allowing anyone to trigger background tasks.
**Learning:** Even if the frontend conditionally hides UI elements (like the 'Trigger Cloud Task' button), the backend mutation endpoint must still verify the user's session.
**Prevention:** Always apply the `@login_required` decorator to any endpoint that performs sensitive operations or modifies application state.
