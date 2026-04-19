import os
from flask import Flask, session, render_template
from flask_wtf.csrf import CSRFProtect
from app.auth.google_auth import auth_bp
from app.tasks.worker import tasks_bp
from app.models.user import get_recent_tasks

csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")
    
    # Security Configuration
    # Use secure cookies in production
    app.config.update(
        SESSION_COOKIE_SECURE=os.environ.get("GAE_ENV") == "production",
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )

    # Initialize CSRF protection
    csrf.init_app(app)

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    
    # Exempt the task worker (webhook) from CSRF protection
    from app.tasks.worker import worker
    csrf.exempt(worker)

    @app.route("/")
    def index():
        user = session.get("user")
        recent_tasks = get_recent_tasks()
        return render_template("index.html", user=user, recent_tasks=recent_tasks)
    
    return app
