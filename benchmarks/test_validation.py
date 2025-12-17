"""Benchmarks for FastAPI request validation performance."""

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel


class Item(BaseModel):
    """Item model for testing."""

    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@pytest.fixture
def app():
    """Create a FastAPI app with validation."""
    app = FastAPI()

    @app.post("/items/")
    def create_item(item: Item):
        return item

    @app.get("/users/{user_id}")
    def read_user(user_id: int, skip: int = 0, limit: int = 10):
        return {"user_id": user_id, "skip": skip, "limit": limit}

    return app


@pytest.fixture
def client(app):
    """Create a test client."""
    return TestClient(app)


@pytest.mark.benchmark
def test_pydantic_model_validation(client):
    """Benchmark validation with Pydantic models."""
    response = client.post(
        "/items/",
        json={"name": "Foo", "price": 42.0},
    )
    assert response.status_code == 200


@pytest.mark.benchmark
def test_query_parameter_validation(client):
    """Benchmark validation of query parameters."""
    response = client.get("/users/123?skip=10&limit=20")
    assert response.status_code == 200


@pytest.mark.benchmark
def test_complex_pydantic_model(client):
    """Benchmark validation with more complex Pydantic models."""
    response = client.post(
        "/items/",
        json={
            "name": "Complex Item",
            "description": "A complex item with all fields",
            "price": 99.99,
            "tax": 10.5,
        },
    )
    assert response.status_code == 200
