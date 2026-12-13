import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_addition_api(client):
    response = client.post(
        "/api/calculator/standard",
        json={
            "operation": "add",
            "a": 20,
            "b": 10
        }
    )

    assert response.status_code == 200
    assert response.json["status"] == "success"
    assert response.json["result"] == 30


def test_subtraction_api(client):
    response = client.post(
        "/api/calculator/standard",
        json={
            "operation": "subtract",
            "a": 20,
            "b": 10
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 10


def test_multiplication_api(client):
    response = client.post(
        "/api/calculator/standard",
        json={
            "operation": "multiply",
            "a": 20,
            "b": 10
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 200


def test_division_api(client):
    response = client.post(
        "/api/calculator/standard",
        json={
            "operation": "divide",
            "a": 20,
            "b": 10
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 2


def test_square_root_api(client):
    response = client.post(
        "/api/calculator/standard",
        json={
            "operation": "sqrt",
            "a": 25
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 5


def test_division_by_zero_api(client):
    response = client.post(
        "/api/calculator/standard",
        json={
            "operation": "divide",
            "a": 20,
            "b": 0
        }
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"


def test_invalid_operation_api(client):
    response = client.post(
        "/api/calculator/standard",
        json={
            "operation": "invalid",
            "a": 20,
            "b": 10
        }
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"

def test_malformed_json_api(client):
    response = client.post(
        "/api/calculator/standard",
        data='{"operation": ',
        content_type="application/json"
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"
    assert response.json["message"] == "Request must contain valid JSON."