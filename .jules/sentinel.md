## 2025-05-14 - Broken Authentication on Mutation Endpoints
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and log activity to the database.
**Learning:** Routes that perform state changes or trigger background work often lack server-side authentication if the UI only hides the trigger button for unauthenticated users. Client-side visibility is not a security control.
**Prevention:** Always implement backend session or token verification for every route that performs a mutation (POST, PUT, DELETE), regardless of whether the UI suggests the route is protected.
