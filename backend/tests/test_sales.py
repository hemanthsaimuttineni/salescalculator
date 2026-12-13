import pytest

from calculator.sales import calculate_sales


def test_sales_revenue():
    assert calculate_sales(
        "revenue", price=1000, quantity=10
    ) == 10000


def test_total_cost():
    assert calculate_sales(
        "cost", cost_price=700, quantity=10
    ) == 7000


def test_gross_profit():
    assert calculate_sales(
        "profit", revenue=10000, cost=7000
    ) == 3000


def test_profit_margin():
    assert calculate_sales(
        "margin", profit=3000, revenue=10000
    ) == pytest.approx(30)


def test_markup():
    assert calculate_sales(
        "markup", profit=3000, cost=7000
    ) == pytest.approx(42.857142857)


def test_commission():
    assert calculate_sales(
        "commission", sales_amount=50000, rate=5
    ) == 2500


def test_discount():
    assert calculate_sales(
        "discount", price=1000, rate=10
    ) == 900


def test_successive_discount():
    assert calculate_sales(
        "successive_discount",
        price=1000,
        first_rate=10,
        second_rate=20
    ) == 720


# Error handling tests

def test_negative_sales_price():
    with pytest.raises(ValueError):
        calculate_sales("revenue", price=-100, quantity=5)


def test_zero_revenue_margin():
    with pytest.raises(ValueError):
        calculate_sales("margin", profit=100, revenue=0)


def test_zero_cost_markup():
    with pytest.raises(ValueError):
        calculate_sales("markup", profit=100, cost=0)


def test_invalid_discount():
    with pytest.raises(ValueError):
        calculate_sales("discount", price=1000, rate=120)


def test_invalid_commission():
    with pytest.raises(ValueError):
        calculate_sales(
            "commission", sales_amount=1000, rate=-5
        )


def test_invalid_successive_discount():
    with pytest.raises(ValueError):
        calculate_sales(
            "successive_discount",
            price=1000,
            first_rate=10,
            second_rate=150
        )


def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate_sales("unknown", price=100)