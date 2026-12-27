import pytest

from demo_app.core import clamp, moving_average


def test_clamp_within_and_bounds():
    assert clamp(5, 0, 10) == 5
    assert clamp(-3, 0, 10) == 0
    assert clamp(20, 0, 10) == 10


def test_clamp_invalid_bounds():
    with pytest.raises(ValueError):
        clamp(5, 10, 0)


def test_moving_average_basic():
    assert moving_average([1.0, 2.0, 3.0, 4.0], 2) == [1.5, 2.5, 3.5]
    assert moving_average([1.0], 3) == []


def test_moving_average_invalid_window():
    with pytest.raises(ValueError):
        moving_average([1.0, 2.0], 0)
