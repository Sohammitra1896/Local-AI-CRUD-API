import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db


@pytest.fixture
def client(tmp_path):
    test_db_path = tmp_path / "test_local_ai.db"

    test_engine = create_engine(
        f"sqlite:///{test_db_path}",
        connect_args={"check_same_thread": False}
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    test_engine.dispose()


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_create_record(client):
    response = client.post(
        "/records/",
        json={
            "title": "Test Record",
            "content": "This is an automated test.",
            "category": "testing"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Test Record"


def test_get_all_records(client):
    response = client.get("/records/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_single_record(client):
    created = client.post(
        "/records/",
        json={
            "title": "Single Record",
            "content": "Testing retrieval.",
            "category": "testing"
        }
    )

    record_id = created.json()["id"]
    response = client.get(f"/records/{record_id}")

    assert response.status_code == 200
    assert response.json()["id"] == record_id


def test_update_record(client):
    created = client.post(
        "/records/",
        json={
            "title": "Original Title",
            "content": "Original content.",
            "category": "testing"
        }
    )

    record_id = created.json()["id"]

    response = client.put(
        f"/records/{record_id}",
        json={"title": "Updated Title"}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"


def test_delete_record(client):
    created = client.post(
        "/records/",
        json={
            "title": "Delete Me",
            "content": "Testing deletion.",
            "category": "testing"
        }
    )

    record_id = created.json()["id"]
    response = client.delete(f"/records/{record_id}")

    assert response.status_code == 200
    assert client.get(f"/records/{record_id}").status_code == 404


def test_get_nonexistent_record(client):
    response = client.get("/records/999999")
    assert response.status_code == 404


def test_ai_history_endpoint(client):
    response = client.get("/ai/history")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_delete_nonexistent_conversation(client):
    response = client.delete("/ai/history/999999")
    assert response.status_code == 404
