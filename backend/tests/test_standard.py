import pytest

from calculator.standard import calculate


def test_addition():
    assert calculate("add", 20, 10) == 30


def test_subtraction():
    assert calculate("subtract", 20, 10) == 10


def test_multiplication():
    assert calculate("multiply", 20, 10) == 200


def test_division():
    assert calculate("divide", 20, 10) == 2


def test_modulus():
    assert calculate("modulus", 20, 3) == 2


def test_power():
    assert calculate("power", 2, 3) == 8


def test_square_root():
    assert calculate("sqrt", 25) == 5


def test_percentage():
    assert calculate("percentage", 500, 20) == 100


def test_division_by_zero():
    with pytest.raises(ValueError):
        calculate("divide", 10, 0)


def test_negative_square_root():
    with pytest.raises(ValueError):
        calculate("sqrt", -25)