import pytest
from calculator.margin_markup import calculate_margin_markup


# Test 1: Profit Margin
def test_profit_margin():
    result = calculate_margin_markup(
        "margin",
        cost_price=800,
        selling_price=1000
    )

    assert result == 20


# Test 2: Markup Percentage
def test_markup():
    result = calculate_margin_markup(
        "markup",
        cost_price=800,
        selling_price=1000
    )

    assert result == 25


# Test 3: Selling Price from Margin
def test_selling_price_margin():
    result = calculate_margin_markup(
        "selling_price_margin",
        cost_price=800,
        margin=20
    )

    assert result == 1000


# Test 4: Selling Price from Markup
def test_selling_price_markup():
    result = calculate_margin_markup(
        "selling_price_markup",
        cost_price=800,
        markup=25
    )

    assert result == 1000


# Test 5: Cost Price from Margin
def test_cost_price_margin():
    result = calculate_margin_markup(
        "cost_price_margin",
        selling_price=1000,
        margin=20
    )

    assert result == 800


# Test 6: Zero Selling Price for Margin
def test_zero_selling_price():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "margin",
            cost_price=800,
            selling_price=0
        )


# Test 7: Zero Cost Price for Markup
def test_zero_cost_price():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "markup",
            cost_price=0,
            selling_price=1000
        )


# Test 8: Negative Cost Price
def test_negative_cost_price():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "selling_price_margin",
            cost_price=-800,
            margin=20
        )


# Test 9: Invalid Margin Above 100%
def test_invalid_margin():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "selling_price_margin",
            cost_price=800,
            margin=100
        )


# Test 10: Negative Markup
def test_negative_markup():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "selling_price_markup",
            cost_price=800,
            markup=-10
        )


# Test 11: Unsupported Operation
def test_unsupported_operation():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "invalid",
            cost_price=800,
            selling_price=1000
        )


# Test 12: Non-numeric Input
def test_non_numeric_input():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "margin",
            cost_price="800",
            selling_price=1000
        )


# Test 13: Boolean Input
def test_boolean_input():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "markup",
            cost_price=True,
            selling_price=1000
        )


# Test 14: Infinite Input
def test_infinite_input():
    with pytest.raises(ValueError):
        calculate_margin_markup(
            "margin",
            cost_price=float("inf"),
            selling_price=1000
        )