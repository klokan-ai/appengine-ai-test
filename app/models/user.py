from google.cloud import datastore
import datetime
from google.auth.exceptions import DefaultCredentialsError

try:
    client = datastore.Client()
except DefaultCredentialsError:
    print(
        "Warning: Datastore client could not be initialized (no credentials). Using None."
    )
    client = None


def get_user(email):
    if not client:
        return None
    query = client.query(kind="User")
    query.add_filter("email", "=", email)
    results = list(query.fetch(limit=1))
    return results[0] if results else None


def update_user(email, name):
    if not client:
        return None
    user = get_user(email)
    if not user:
        key = client.key("User")
        user = datastore.Entity(key=key)

    user.update(
        {
            "email": email,
            "name": name,
            "last_login": datetime.datetime.now(datetime.timezone.utc),
        }
    )
    client.put(user)
    return user


def log_task(status):
    if not client:
        print(f"Mock Log: {status}")
        return None
    key = client.key("TaskLog")
    log_entry = datastore.Entity(key=key)
    log_entry.update(
        {"status": status, "timestamp": datetime.datetime.now(datetime.timezone.utc)}
    )
    client.put(log_entry)
    return log_entry


def get_recent_tasks(limit=10):
    if not client:
        return []
    query = client.query(kind="TaskLog")
    query.order = ["-timestamp"]
    return list(query.fetch(limit=limit))
