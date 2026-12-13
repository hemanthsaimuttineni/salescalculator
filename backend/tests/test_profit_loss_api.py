import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


# Test 1: Profit calculation
def test_profit_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "profit",
            "cost_price": 1000,
            "selling_price": 1200
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["result"]["profit"] == 200
    assert data["result"]["profit_percentage"] == 20


# Test 2: Loss calculation
def test_loss_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "loss",
            "cost_price": 1000,
            "selling_price": 800
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["result"]["loss"] == 200
    assert data["result"]["loss_percentage"] == 20


# Test 3: Analyze profit
def test_analyze_profit_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "analyze",
            "cost_price": 1000,
            "selling_price": 1200
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["result"]["status"] == "profit"
    assert data["result"]["profit"] == 200


# Test 4: Analyze loss
def test_analyze_loss_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "analyze",
            "cost_price": 1000,
            "selling_price": 800
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["result"]["status"] == "loss"
    assert data["result"]["loss"] == 200


# Test 5: Break-even analysis
def test_break_even_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "analyze",
            "cost_price": 1000,
            "selling_price": 1000
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["result"]["status"] == "no_profit_no_loss"
    assert data["result"]["profit_or_loss"] == 0


# Test 6: Invalid profit operation
def test_invalid_profit_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "profit",
            "cost_price": 1000,
            "selling_price": 800
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 7: Invalid loss operation
def test_invalid_loss_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "loss",
            "cost_price": 1000,
            "selling_price": 1200
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 8: Zero cost price
def test_zero_cost_price_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "analyze",
            "cost_price": 0,
            "selling_price": 1000
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 9: Negative selling price
def test_negative_selling_price_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "analyze",
            "cost_price": 1000,
            "selling_price": -500
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


# Test 10: Unsupported operation
def test_unsupported_operation_api(client):
    response = client.post(
        "/api/calculator/profit-loss",
        json={
            "operation": "invalid",
            "cost_price": 1000,
            "selling_price": 1200
        }
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"