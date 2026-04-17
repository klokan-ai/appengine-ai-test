import os
from flask import Flask, session, render_template
from flask_wtf.csrf import CSRFProtect
from app.auth.google_auth import auth_bp
from app.tasks.worker import tasks_bp
from app.models.user import get_recent_tasks

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")
    
    # Session security
    # Only use Secure cookies if not in debug/local development
    app.config['SESSION_COOKIE_SECURE'] = os.environ.get('GAE_ENV') == 'production'
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

    # CSRF Protection
    csrf = CSRFProtect(app)

    # Exempt Cloud Tasks worker from CSRF (webhook)
    from app.tasks.worker import worker
    csrf.exempt(worker)

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    
    @app.route("/")
    def index():
        user = session.get("user")
        recent_tasks = get_recent_tasks()
        return render_template("index.html", user=user, recent_tasks=recent_tasks)
    
    return app
