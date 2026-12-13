import pytest

from calculator.profit_loss import calculate_profit_loss


def test_profit_calculation():
    result = calculate_profit_loss(
        "profit",
        cost_price=1000,
        selling_price=1200
    )

    assert result["profit"] == 200
    assert result["profit_percentage"] == 20


def test_loss_calculation():
    result = calculate_profit_loss(
        "loss",
        cost_price=1000,
        selling_price=800
    )

    assert result["loss"] == 200
    assert result["loss_percentage"] == 20


def test_analyze_profit():
    result = calculate_profit_loss(
        "analyze",
        cost_price=1000,
        selling_price=1200
    )

    assert result["status"] == "profit"
    assert result["profit"] == 200


def test_analyze_loss():
    result = calculate_profit_loss(
        "analyze",
        cost_price=1000,
        selling_price=800
    )

    assert result["status"] == "loss"
    assert result["loss"] == 200


def test_no_profit_no_loss():
    result = calculate_profit_loss(
        "analyze",
        cost_price=1000,
        selling_price=1000
    )

    assert result["status"] == "no_profit_no_loss"
    assert result["profit_or_loss"] == 0


def test_invalid_profit_operation():
    with pytest.raises(ValueError):
        calculate_profit_loss(
            "profit",
            cost_price=1000,
            selling_price=800
        )


def test_invalid_loss_operation():
    with pytest.raises(ValueError):
        calculate_profit_loss(
            "loss",
            cost_price=1000,
            selling_price=1200
        )


def test_zero_cost_price():
    with pytest.raises(ValueError):
        calculate_profit_loss(
            "analyze",
            cost_price=0,
            selling_price=1000
        )


def test_negative_cost_price():
    with pytest.raises(ValueError):
        calculate_profit_loss(
            "analyze",
            cost_price=-1000,
            selling_price=1200
        )


def test_negative_selling_price():
    with pytest.raises(ValueError):
        calculate_profit_loss(
            "analyze",
            cost_price=1000,
            selling_price=-500
        )


def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate_profit_loss(
            "unknown",
            cost_price=1000,
            selling_price=1200
        )