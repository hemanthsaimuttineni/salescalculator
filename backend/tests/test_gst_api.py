import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_gst_exclusive_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "exclusive",
            "amount": 1000,
            "rate": 18
        }
    )

    assert response.status_code == 200
    assert response.json["result"]["base_amount"] == 1000
    assert response.json["result"]["gst_amount"] == 180
    assert response.json["result"]["total_amount"] == 1180


def test_gst_inclusive_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "inclusive",
            "amount": 1180,
            "rate": 18
        }
    )

    assert response.status_code == 200
    assert response.json["result"]["base_amount"] == pytest.approx(1000)
    assert response.json["result"]["gst_amount"] == pytest.approx(180)


def test_cgst_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "exclusive",
            "amount": 1000,
            "rate": 18
        }
    )

    assert response.json["result"]["cgst"] == 90


def test_sgst_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "exclusive",
            "amount": 1000,
            "rate": 18
        }
    )

    assert response.json["result"]["sgst"] == 90


def test_igst_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "exclusive",
            "amount": 1000,
            "rate": 18
        }
    )

    assert response.json["result"]["igst"] == 180


def test_invalid_gst_rate_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "exclusive",
            "amount": 1000,
            "rate": -18
        }
    )

    assert response.status_code == 400


def test_invalid_operation_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "unknown",
            "amount": 1000,
            "rate": 18
        }
    )

    assert response.status_code == 400


def test_missing_amount_api(client):
    response = client.post(
        "/api/calculator/gst",
        json={
            "operation": "exclusive",
            "rate": 18
        }
    )

    assert response.status_code == 400