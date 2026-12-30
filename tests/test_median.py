import pytest

from median import mean, median


def test_median_odd():
    assert median([3, 1, 2]) == 2
    assert median([5]) == 5


def test_mean():
    assert mean([1, 2]) == 1.5


def test_median_empty():
    with pytest.raises(ValueError):
        median([])


def test_median_even():
    assert median([1, 2, 3, 4]) == 2.5
