import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_sales_revenue_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "revenue",
            "price": 1000,
            "quantity": 10
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 10000


def test_total_cost_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "cost",
            "cost_price": 700,
            "quantity": 10
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 7000


def test_gross_profit_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "profit",
            "revenue": 10000,
            "cost": 7000
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 3000


def test_profit_margin_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "margin",
            "profit": 3000,
            "revenue": 10000
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == pytest.approx(30)


def test_markup_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "markup",
            "profit": 3000,
            "cost": 7000
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == pytest.approx(42.857142857)


def test_commission_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "commission",
            "sales_amount": 50000,
            "rate": 5
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 2500


def test_discount_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "discount",
            "price": 1000,
            "rate": 10
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 900


def test_successive_discount_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "successive_discount",
            "price": 1000,
            "first_rate": 10,
            "second_rate": 20
        }
    )

    assert response.status_code == 200
    assert response.json["result"] == 720


def test_invalid_discount_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "discount",
            "price": 1000,
            "rate": 150
        }
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"


def test_invalid_operation_api(client):
    response = client.post(
        "/api/calculator/sales",
        json={
            "operation": "unknown",
            "price": 100
        }
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"