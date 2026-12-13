import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_square_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "square", "a": 5}
    )

    assert response.status_code == 200
    assert response.json["result"] == 25


def test_cube_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "cube", "a": 3}
    )

    assert response.status_code == 200
    assert response.json["result"] == 27


def test_square_root_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "sqrt", "a": 64}
    )

    assert response.status_code == 200
    assert response.json["result"] == 8


def test_sine_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "sin", "a": 30}
    )

    assert response.status_code == 200
    assert response.json["result"] == pytest.approx(0.5)


def test_cosine_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "cos", "a": 60}
    )

    assert response.status_code == 200
    assert response.json["result"] == pytest.approx(0.5)


def test_tangent_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "tan", "a": 45}
    )

    assert response.status_code == 200
    assert response.json["result"] == pytest.approx(1)


def test_factorial_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "factorial", "a": 5}
    )

    assert response.status_code == 200
    assert response.json["result"] == 120


def test_logarithm_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "log", "a": 100}
    )

    assert response.status_code == 200
    assert response.json["result"] == 2


def test_power_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "power", "a": 2, "b": 4}
    )

    assert response.status_code == 200
    assert response.json["result"] == 16


def test_negative_square_root_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "sqrt", "a": -9}
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"


def test_invalid_operation_api(client):
    response = client.post(
        "/api/calculator/scientific",
        json={"operation": "unknown", "a": 10}
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"