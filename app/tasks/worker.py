import os
import json
from google.cloud import tasks_v2
from flask import Blueprint, request, jsonify, url_for, session
from app.models.user import log_task
from google.auth.exceptions import DefaultCredentialsError

tasks_bp = Blueprint('tasks', __name__)

# Cloud Tasks Client
try:
    client = tasks_v2.CloudTasksClient()
except DefaultCredentialsError:
    print("Warning: Cloud Tasks client could not be initialized (no credentials). Using None.")
    client = None

@tasks_bp.route("/tasks/create", methods=["POST"])
def create_task():
    # SECURITY: Ensure only authenticated users can trigger background tasks.
    if not session.get("user"):
        return jsonify({"error": "Unauthorized"}), 401

    if not client:
        log_task("Mock: Task created (no client)")
        return jsonify({"status": "mock_success", "task_id": "mock-task-id"})
    
    project = os.environ.get("GOOGLE_CLOUD_PROJECT")
    queue = os.environ.get("CLOUD_TASKS_QUEUE", "default")
    location = os.environ.get("CLOUD_TASKS_LOCATION", "us-central1")

    # Construct the fully qualified queue name.
    parent = client.queue_path(project, location, queue)

    # Construct the request body.
    url = url_for('tasks.worker', _external=True)
    task = {
        "http_request": {
            "http_method": tasks_v2.HttpMethod.POST,
            "url": url,
            "headers": {"Content-type": "application/json"},
            "body": json.dumps({"status": "Task enqueued"}).encode(),
        }
    }

    # Create the task.
    response = client.create_task(request={"parent": parent, "task": task})
    
    # Log the action in Datastore (initially)
    log_task("Task created: " + response.name)
    
    return jsonify({"status": "success", "task_id": response.name})

@tasks_bp.route("/tasks/worker", methods=["POST"])
def worker():
    # SECURITY: Verify that this request is actually coming from Cloud Tasks.
    # Google App Engine adds this header to requests from Cloud Tasks.
    if not request.headers.get("X-AppEngine-QueueName"):
        return "Forbidden: Missing required Cloud Tasks header", 403

    # This route is called by the Cloud Tasks worker.
    data = request.get_json(silent=True) or {}
    status = data.get("status", "Task processed")
    
    # Log the task processing in Datastore
    log_task("Task worker processed: " + status)
    
    return "OK", 200
