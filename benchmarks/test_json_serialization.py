"""Benchmarks for FastAPI JSON serialization performance."""

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel


class User(BaseModel):
    """User model for testing."""

    id: int
    name: str
    email: str
    is_active: bool = True


@pytest.fixture
def app():
    """Create a FastAPI app with JSON responses."""
    app = FastAPI()

    @app.get("/users/{user_id}")
    def get_user(user_id: int):
        return User(
            id=user_id,
            name="John Doe",
            email="john@example.com",
        )

    @app.get("/users")
    def get_users():
        return [
            User(id=i, name=f"User {i}", email=f"user{i}@example.com")
            for i in range(100)
        ]

    return app


@pytest.fixture
def client(app):
    """Create a test client."""
    return TestClient(app)


@pytest.mark.benchmark
def test_single_model_serialization(client):
    """Benchmark serialization of a single Pydantic model."""
    response = client.get("/users/1")
    assert response.status_code == 200


@pytest.mark.benchmark
def test_list_serialization(client):
    """Benchmark serialization of a list of models."""
    response = client.get("/users")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 100
