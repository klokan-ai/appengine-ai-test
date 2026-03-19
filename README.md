# App Engine Python Hello World

This is a clean, visually appealing Hello World project for Google App Engine (Standard) using Flask, Datastore, Cloud Tasks, Google Auth, Jinja2, and SCSS.

## Features
- **Flask Backend:** Modern and lightweight.
- **Google OAuth2:** Secure sign-in.
- **Datastore:** Persistent storage for user profiles and task logs.
- **Cloud Tasks:** Background job processing.
- **SCSS:** Modern styling with variables and nested rules, compiled to CSS.
- **Responsive Design:** Clean UI using CSS Flexbox/Grid.

## Prerequisites
1.  **Google Cloud Project:** Create one at [console.cloud.google.com](https://console.cloud.google.com).
2.  **Enable APIs:** Enable Datastore, Cloud Tasks, and Cloud Build APIs.
3.  **Google OAuth Credentials:**
    - Go to **APIs & Services > Credentials**.
    - Create an **OAuth 2.0 Client ID** (Web Application).
    - Add `http://localhost:8080/callback` (for local testing) and `https://YOUR_PROJECT_ID.appspot.com/callback` (for staging) to **Authorized redirect URIs**.
    - Download the JSON file and save it as `client_secret.json` in the project root.

## Local Development
1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
2.  Compile SCSS:
    ```bash
    python3 scripts/compile_scss.py
    ```
3.  Run locally:
    ```bash
    export GOOGLE_APPLICATION_CREDENTIALS="path-to-your-service-account-key.json"
    export GOOGLE_CLOUD_PROJECT="your-project-id"
    python3 main.py
    ```

## Deployment to Staging
1.  Edit `app.yaml` and `deploy.sh` to replace `your-project-id` with your actual GCP Project ID.
2.  Run the deployment script:
    ```bash
    ./deploy.sh
    ```

## Project Structure
- `app/`: Main application package.
  - `auth/`: Google OAuth implementation.
  - `models/`: Datastore entities.
  - `tasks/`: Cloud Tasks handlers.
  - `templates/`: Jinja2 templates.
  - `scss/`: Source SCSS files.
  - `static/`: Compiled CSS and other assets.
- `scripts/`: Build and utility scripts.
- `app.yaml`: GAE configuration.
- `main.py`: Entry point.
