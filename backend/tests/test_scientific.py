import pytest

from calculator.scientific import calculate_scientific


def test_square():
    assert calculate_scientific("square", 5) == 25


def test_cube():
    assert calculate_scientific("cube", 3) == 27


def test_square_root():
    assert calculate_scientific("sqrt", 64) == 8


def test_cube_root():
    assert calculate_scientific("cbrt", 27) == pytest.approx(3)


def test_sine():
    assert calculate_scientific("sin", 30) == pytest.approx(0.5)


def test_cosine():
    assert calculate_scientific("cos", 60) == pytest.approx(0.5)


def test_tangent():
    assert calculate_scientific("tan", 45) == pytest.approx(1)


def test_natural_log():
    assert calculate_scientific("ln", 1) == 0


def test_log_base_10():
    assert calculate_scientific("log", 100) == 2


def test_factorial():
    assert calculate_scientific("factorial", 5) == 120


def test_absolute_value():
    assert calculate_scientific("abs", -25) == 25


def test_round():
    assert calculate_scientific("round", 5.7) == 6


def test_power():
    assert calculate_scientific("power", 2, 4) == 16


def test_negative_square_root():
    with pytest.raises(ValueError):
        calculate_scientific("sqrt", -9)


def test_negative_factorial():
    with pytest.raises(ValueError):
        calculate_scientific("factorial", -5)


def test_invalid_logarithm():
    with pytest.raises(ValueError):
        calculate_scientific("log", 0)


def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate_scientific("unknown", 10)