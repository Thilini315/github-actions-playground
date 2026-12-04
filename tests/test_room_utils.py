import pytest

from room_utils import average, celsius_to_fahrenheit, is_co2_ok


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212


def test_co2_below_limit_is_ok():
    assert is_co2_ok(600) is True


def test_co2_at_limit_is_not_ok():
    assert is_co2_ok(1000) is False


def test_co2_negative_raises_error():
    with pytest.raises(ValueError):
        is_co2_ok(-5)


def test_average():
    assert average([20, 22, 24]) == 22


def test_average_empty_list_raises_error():
    with pytest.raises(ValueError):
        average([])
