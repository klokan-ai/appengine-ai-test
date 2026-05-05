## 2026-05-22 - Unauthenticated Mutation Endpoint
**Vulnerability:** The `/tasks/create` endpoint was accessible via POST request without any authentication check, allowing anyone to trigger Cloud Tasks and log activity to Datastore.
**Learning:** Blueprint-level routes that perform mutations often lack authentication if the only gate is UI-level visibility (conditional rendering of the form in `index.html`).
**Prevention:** Always verify the session state or authentication tokens on every route that performs data modification or triggers external services.
