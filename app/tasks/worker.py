import os
import json
from google.cloud import tasks_v2
from flask import Blueprint, request, jsonify, url_for, abort
from app.models.user import log_task
from google.auth.exceptions import DefaultCredentialsError
from app.auth.google_auth import login_required

tasks_bp = Blueprint('tasks', __name__)

# Cloud Tasks Client
try:
    client = tasks_v2.CloudTasksClient()
except DefaultCredentialsError:
    print("Warning: Cloud Tasks client could not be initialized (no credentials). Using None.")
    client = None

@tasks_bp.route("/tasks/create", methods=["POST"])
@login_required
def create_task():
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
    # This route is called by the Cloud Tasks worker.
    # Security: Verify that the request came from Cloud Tasks.
    # App Engine automatically strips these headers if they are sent by an external client.
    if not request.headers.get('X-AppEngine-QueueName'):
        return abort(403, description="Unauthorized: This endpoint is only for Cloud Tasks workers.")

    data = request.get_json(silent=True) or {}
    status = data.get("status", "Task processed")
    
    # Log the task processing in Datastore
    log_task("Task worker processed: " + status)
    
    return "OK", 200
