"""Benchmarks for FastAPI routing performance."""

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient


@pytest.fixture
def app():
    """Create a FastAPI app with multiple routes."""
    app = FastAPI()

    @app.get("/")
    def read_root():
        return {"message": "Hello World"}

    @app.get("/items/{item_id}")
    def read_item(item_id: int, q: str | None = None):
        return {"item_id": item_id, "q": q}

    @app.post("/items/")
    def create_item(name: str, price: float):
        return {"name": name, "price": price}

    return app


@pytest.fixture
def client(app):
    """Create a test client."""
    return TestClient(app)


@pytest.mark.benchmark
def test_simple_get_request(client):
    """Benchmark a simple GET request."""
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.benchmark
def test_parametrized_route(client):
    """Benchmark a route with path parameters."""
    response = client.get("/items/42?q=test")
    assert response.status_code == 200


@pytest.mark.benchmark
def test_post_request(client):
    """Benchmark a POST request with query parameters."""
    response = client.post("/items/?name=Foo&price=42.0")
    assert response.status_code == 200
