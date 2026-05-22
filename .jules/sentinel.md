## 2025-05-22 - Missing Access Control on Cloud Task Endpoints
**Vulnerability:** Endpoints responsible for creating and processing background tasks were accessible without authentication or origin verification, allowing any external user to trigger potentially expensive or state-changing operations.
**Learning:** In App Engine/Cloud Tasks architectures, it's a common oversight to assume that worker endpoints are private because they aren't linked in the UI. Explicitly checking for App Engine-specific headers (like `X-AppEngine-QueueName`) is necessary for basic origin verification.
**Prevention:** Always verify the session for any endpoint that performs mutations and validate platform-specific headers for internal worker routes.
