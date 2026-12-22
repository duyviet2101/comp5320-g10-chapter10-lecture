import pytest

from src.quote import quote


def test_one_black_page():
    assert quote(20, 1) == 1.30


def test_colour_costs_more():
    assert quote(10, 1, colour=True) == 2.20


def test_duplex_uses_half_the_paper():
    assert quote(20, 2, duplex=True) == 2.20


def test_student_discount():
    assert quote(20, 10, member="student") == 11.70


def test_no_pages():
    with pytest.raises(ValueError):
        quote(0, 1)
