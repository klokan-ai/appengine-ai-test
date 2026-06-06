import os
import functools
import google_auth_oauthlib.flow
from flask import Blueprint, current_app, redirect, request, session, url_for, flash, jsonify
import google.oauth2.id_token
from google.auth.transport import requests
from app.models.user import update_user

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    """
    Decorator to ensure that a user is logged in before accessing a route.
    Returns a 401 Unauthorized JSON response if the user is not authenticated.
    """
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            # Security: Prevent unauthorized access to sensitive endpoints
            return jsonify({"error": "Unauthorized"}), 401
        return f(*args, **kwargs)
    return decorated_function

# This is usually a JSON file you download from the Google Cloud Console.
CLIENT_SECRETS_FILE = os.environ.get("CLIENT_SECRETS_FILE", "client_secret.json")

SCOPES = [
    "https://www.googleapis.com/auth/userinfo.profile",
    "https://www.googleapis.com/auth/userinfo.email",
    "openid"
]

@auth_bp.route("/login")
def login():
    if not os.path.exists(CLIENT_SECRETS_FILE):
        flash("Error: client_secret.json is missing. Check your project setup.")
        return redirect(url_for('index'))

    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE, scopes=SCOPES)

    # Use a secure, unique URL for the redirect.
    flow.redirect_uri = url_for('auth.callback', _external=True)

    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true")

    session["state"] = state
    return redirect(authorization_url)

@auth_bp.route("/callback")
def callback():
    state = session.get("state")
    if not state:
        return "State missing in session", 400

    flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE, scopes=SCOPES, state=state)
    flow.redirect_uri = url_for('auth.callback', _external=True)

    authorization_response = request.url
    flow.fetch_token(authorization_response=authorization_response)

    credentials = flow.credentials
    request_session = requests.Request()

    id_info = google.oauth2.id_token.verify_oauth2_token(
        credentials.id_token, request_session)

    # Update or create user in Datastore
    user_info = {
        'email': id_info.get('email'),
        'name': id_info.get('name'),
        'picture': id_info.get('picture')
    }
    
    update_user(user_info['email'], user_info['name'])
    
    session["user"] = user_info
    return redirect(url_for("index"))

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))
