## 2026-05-20 - Backend Authentication Gap
**Vulnerability:** The `/tasks/create` endpoint allowed unauthenticated users to trigger background tasks and log data to Datastore, despite the UI hiding the trigger button from guests.
**Learning:** Security by obscurity (hiding UI elements) is insufficient. Backend routes that perform mutations must explicitly verify the user session.
**Prevention:** Always verify `session.get("user")` in routes that modify state or trigger external services.

## 2026-05-20 - Cloud Task Worker Source Verification
**Vulnerability:** The `/tasks/worker` endpoint was publicly accessible and would process any POST request, potentially leading to log spam or unauthorized processing.
**Learning:** Cloud Tasks on App Engine include specific headers like `X-AppEngine-QueueName` that are only reliably present and accurate when the request originates from the Cloud Tasks service itself (internal to GCP).
**Prevention:** Verify the presence of `X-AppEngine-QueueName` for all internal task worker endpoints.
