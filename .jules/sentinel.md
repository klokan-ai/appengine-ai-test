# Sentinel Journal

## 2025-05-25 - [Authentication Enforcement for Mutation Endpoints]
**Vulnerability:** Mutation endpoints (like task creation) were accessible to unauthenticated users via direct POST requests, despite being hidden in the UI.
**Learning:** Relying on UI-level conditional rendering for security is insufficient; backend route-level authentication checks are mandatory for all sensitive operations.
**Prevention:** Implement a standard authentication check (e.g., `session.get("user")`) at the beginning of all routes that perform actions or access private data.

## 2025-05-25 - [Worker Endpoint Source Verification]
**Vulnerability:** The worker endpoint was publicly accessible, allowing anyone to trigger task processing logic.
**Learning:** Cloud Tasks infrastructure provides headers like `X-AppEngine-QueueName` that are stripped from external requests, providing a simple way to verify the request source.
**Prevention:** Use infrastructure-provided headers to verify that internal-only endpoints are indeed called by the expected service.
