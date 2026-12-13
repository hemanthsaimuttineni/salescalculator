import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


# Test 1: Profit Margin
def test_margin_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "margin",
            "cost_price": 800,
            "selling_price": 1000
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["result"] == 20


# Test 2: Markup
def test_markup_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "markup",
            "cost_price": 800,
            "selling_price": 1000
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["result"] == 25


# Test 3: Selling Price from Margin
def test_selling_price_margin_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "selling_price_margin",
            "cost_price": 800,
            "margin": 20
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["result"] == 1000


# Test 4: Selling Price from Markup
def test_selling_price_markup_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "selling_price_markup",
            "cost_price": 800,
            "markup": 25
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["result"] == 1000


# Test 5: Cost Price from Margin
def test_cost_price_margin_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "cost_price_margin",
            "selling_price": 1000,
            "margin": 20
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["result"] == 800


# Test 6: Zero Selling Price
def test_zero_selling_price_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "margin",
            "cost_price": 800,
            "selling_price": 0
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 7: Zero Cost Price
def test_zero_cost_price_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "markup",
            "cost_price": 0,
            "selling_price": 1000
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 8: Invalid Margin
def test_invalid_margin_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "selling_price_margin",
            "cost_price": 800,
            "margin": 100
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 9: Negative Markup
def test_negative_markup_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "selling_price_markup",
            "cost_price": 800,
            "markup": -10
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 10: Unsupported Operation
def test_unsupported_operation_api(client):
    response = client.post(
        "/api/calculator/margin-markup",
        json={
            "operation": "invalid",
            "cost_price": 800,
            "selling_price": 1000
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"