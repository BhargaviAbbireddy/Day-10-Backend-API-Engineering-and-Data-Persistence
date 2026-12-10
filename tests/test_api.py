from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.database import Base, get_db
from src.main import app
from src.models import User


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False)
Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def seed_user():
    db = TestingSessionLocal()
    user = db.query(User).filter_by(email="learner@example.com").first()
    if user is None:
        user = User(name="Learner", email="learner@example.com")
        db.add(user)
        db.commit()
        db.refresh(user)
    requester_id = user.id
    db.close()
    return requester_id


def test_create_list_patch_delete_ticket():
    requester_id = seed_user()
    create = client.post(
        "/tickets",
        json={
            "title": "Laptop issue",
            "description": "Laptop does not start",
            "category": "hardware",
            "priority": "high",
            "requester_id": requester_id,
        },
    )
    assert create.status_code == 201
    ticket_id = create.json()["id"]

    listed = client.get("/tickets?priority=high&page=1&page_size=10")
    assert listed.status_code == 200
    assert any(item["id"] == ticket_id for item in listed.json())

    patched = client.patch(
        f"/tickets/{ticket_id}",
        json={"status": "in_progress"},
    )
    assert patched.status_code == 200
    assert patched.json()["status"] == "in_progress"

    deleted = client.delete(f"/tickets/{ticket_id}")
    assert deleted.status_code == 204
    assert client.get(f"/tickets/{ticket_id}").status_code == 404


def test_validation_returns_problem_details():
    requester_id = seed_user()
    response = client.post(
        "/tickets",
        json={
            "title": "x",
            "description": "short",
            "category": "it",
            "priority": "urgent",
            "requester_id": requester_id,
        },
    )
    assert response.status_code == 422
    body = response.json()
    assert body["status"] == 422
    assert body["title"] == "Validation error"
