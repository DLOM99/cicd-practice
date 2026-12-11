import pytest

from backend.split import split_bill


def test_even_split():
    assert split_bill(900, 3) == [300, 300, 300]


def test_leftover_cents_go_to_first_people():
    assert split_bill(1000, 3) == [334, 333, 333]


def test_shares_always_add_up_to_total():
    for total in range(0, 2000, 7):
        for people in range(1, 6):
            assert sum(split_bill(total, people)) == total


def test_zero_people_is_rejected():
    with pytest.raises(ValueError):
        split_bill(500, 0)
