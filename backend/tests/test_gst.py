import pytest

from calculator.gst import calculate_gst


def test_gst_exclusive():
    result = calculate_gst(
        "exclusive",
        amount=1000,
        rate=18
    )

    assert result["base_amount"] == 1000
    assert result["gst_amount"] == 180
    assert result["total_amount"] == 1180


def test_gst_inclusive():
    result = calculate_gst(
        "inclusive",
        amount=1180,
        rate=18
    )

    assert result["base_amount"] == pytest.approx(1000)
    assert result["gst_amount"] == pytest.approx(180)
    assert result["total_amount"] == 1180


def test_cgst_calculation():
    result = calculate_gst(
        "exclusive",
        amount=1000,
        rate=18
    )

    assert result["cgst"] == 90


def test_sgst_calculation():
    result = calculate_gst(
        "exclusive",
        amount=1000,
        rate=18
    )

    assert result["sgst"] == 90


def test_igst_calculation():
    result = calculate_gst(
        "exclusive",
        amount=1000,
        rate=18
    )

    assert result["igst"] == 180


def test_zero_gst():
    result = calculate_gst(
        "exclusive",
        amount=1000,
        rate=0
    )

    assert result["gst_amount"] == 0
    assert result["total_amount"] == 1000


def test_negative_amount():
    with pytest.raises(ValueError):
        calculate_gst(
            "exclusive",
            amount=-1000,
            rate=18
        )


def test_negative_gst_rate():
    with pytest.raises(ValueError):
        calculate_gst(
            "exclusive",
            amount=1000,
            rate=-18
        )


def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate_gst(
            "unknown",
            amount=1000,
            rate=18
        )


def test_missing_amount():
    with pytest.raises(ValueError):
        calculate_gst(
            "exclusive",
            rate=18
        )