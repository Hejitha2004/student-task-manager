
import pytest
from app import create_app


@pytest.fixture
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "DATABASE": str(tmp_path / "test_tasks.db"),
        "SECRET_KEY": "test-secret-key"
    })

    return app


@pytest.fixture
def client(app):
    return app.test_client()


def test_homepage_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"StudyFlow" in response.data


def test_add_task(client):
    response = client.post("/add", data={
        "title": "Complete Python assignment",
        "description": "Finish the Flask project",
        "due_date": "2026-12-20",
        "priority": "High"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Complete Python assignment" in response.data
    assert b"Task added successfully!" in response.data


def test_add_task_without_title(client):
    response = client.post("/add", data={
        "title": "",
        "description": "Missing title",
        "priority": "Medium"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Task title is required." in response.data


def test_update_task_status(client):
    client.post("/add", data={
        "title": "Test task",
        "description": "Testing status update",
        "due_date": "",
        "priority": "Medium"
    })

    with client.application.app_context():
        from app import models
        task = models.get_all_tasks()[0]
        task_id = task["id"]

    response = client.post(
        f"/update/{task_id}",
        data={"status": "Completed"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Task status updated!" in response.data


def test_delete_task(client):
    client.post("/add", data={
        "title": "Task to delete",
        "description": "Delete this task",
        "due_date": "",
        "priority": "Low"
    })

    with client.application.app_context():
        from app import models
        task = models.get_all_tasks()[0]
        task_id = task["id"]

    response = client.post(
        f"/delete/{task_id}",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Task deleted successfully!" in response.data
    assert b"Task to delete" not in response.data
