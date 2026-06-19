## 2025-05-15 - [Broken Authentication on Task Creation]
**Vulnerability:** The `/tasks/create` endpoint was publicly accessible via POST requests, allowing any unauthenticated user to trigger Cloud Tasks and potentially incur costs or abuse background processing logic.
**Learning:** Blueprint-level routes that perform mutations (like task creation) often lack authentication if UI-level visibility (conditional rendering) is the only existing gate; backend verification of session state is required for each such route.
**Prevention:** Always implement and apply a server-side authentication check (e.g., `@login_required` decorator) for any endpoint that modifies state or triggers backend processes, regardless of whether the UI hides the triggering element.

## 2025-05-15 - [Unprotected Internal Worker Endpoint]
**Vulnerability:** The `/tasks/worker` endpoint was exposed and could be triggered by external actors, potentially leading to unauthorized execution of background worker logic.
**Learning:** Cloud Tasks worker endpoints on App Engine can be secured by verifying App Engine-specific headers (like `X-AppEngine-QueueName`) which are automatically stripped from external requests.
**Prevention:** Validate internal-only headers for any endpoint intended to be called exclusively by Cloud Tasks or other App Engine services.
