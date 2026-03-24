## 2026-03-24 - [Securing Cloud Task Endpoints]
**Vulnerability:** The /tasks/worker endpoint was accessible from the public internet, allowing anyone to trigger task processing logic.
**Learning:** App Engine strips certain headers (like X-Appengine-Queuename) from external requests, making their presence a reliable indicator that a request originated from within the App Engine/Cloud Tasks environment.
**Prevention:** Always verify internal service headers for endpoints intended only for Cloud Task workers.

## 2026-03-24 - [Global Security Headers]
**Vulnerability:** The application lacked basic defensive security headers, making it more susceptible to clickjacking and MIME-type sniffing.
**Learning:** Flask's @app.after_request hook is an efficient way to apply security headers across all blueprints and routes.
**Prevention:** Implement X-Content-Type-Options, X-Frame-Options, and Strict-Transport-Security globally at the application factory level.
