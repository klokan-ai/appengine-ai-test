import os
from flask import Flask, session, render_template
from flask_seasurf import SeaSurf
from app.auth.google_auth import auth_bp
from app.tasks.worker import tasks_bp
from app.models.user import get_recent_tasks

csrf = SeaSurf()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")
    
    # CSRF protection
    csrf.init_app(app)

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    
    @app.route("/")
    def index():
        user = session.get("user")
        recent_tasks = get_recent_tasks()
        return render_template("index.html", user=user, recent_tasks=recent_tasks)
    
    return app
