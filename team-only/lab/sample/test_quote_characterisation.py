"""Characterisation tests for quote().

These record what the code does today, not what it should do.
Expected values came from running the code. Comments marked "Odd:" flag
behaviour that may be a bug. Do not "fix" an expected value without first
deciding to change the behaviour.
"""
import pytest

from src.quote import quote


def check(expected, pages, copies, **options):
    assert quote(pages, copies, **options) == expected


# --- pages and copies -------------------------------------------------------

@pytest.mark.parametrize("pages, copies", [
    (0, 1), (1, 0), (0, 0), (-1, 1), (1, -1), (-1, -1),
])
def test_zero_or_negative_pages_or_copies(pages, copies):
    with pytest.raises(ValueError, match="^pages and copies must be positive$"):
        quote(pages, copies)


def test_smallest_whole_job():
    check(0.50, 1, 1)


# Odd: fractions of a page or a copy are accepted.
@pytest.mark.parametrize("pages, copies, expected", [
    (0.5, 1, 0.50),
    (1, 0.5, 0.50),
    (20, 2.5, 3.25),
])
def test_fractional_pages_or_copies(pages, copies, expected):
    check(expected, pages, copies)


@pytest.mark.parametrize("args", [(), (1,)])
def test_missing_arguments(args):
    with pytest.raises(TypeError, match="missing .* required positional argument"):
        quote(*args)


@pytest.mark.parametrize("pages, copies", [
    (None, 1), (1, None), ("1", 1), (1, "1"),
])
def test_pages_or_copies_of_wrong_type(pages, copies):
    with pytest.raises(TypeError):
        quote(pages, copies)


# --- paper ------------------------------------------------------------------

# Odd: paper names are case sensitive.
@pytest.mark.parametrize("paper", ["a5", "A4", "A3", "", None])
def test_unknown_paper(paper):
    with pytest.raises(KeyError) as error:
        quote(10, 1, paper=paper)
    assert error.value.args == (paper,)


def test_pages_are_checked_before_paper():
    with pytest.raises(ValueError):
        quote(0, 1, paper="a5")


@pytest.mark.parametrize("paper, colour, duplex, pages, expected", [
    ("a4", False, False, 20, 1.30),
    ("a4", False, False, 21, 1.37),
    ("a4", False, True, 20, 1.10),
    ("a4", False, True, 21, 1.17),
    ("a4", True, False, 20, 4.40),
    ("a4", True, False, 21, 4.62),
    ("a4", True, True, 20, 4.20),
    ("a4", True, True, 21, 4.42),
    ("a3", False, False, 20, 2.60),
    ("a3", False, False, 21, 2.73),
    ("a3", False, True, 20, 2.20),
    ("a3", False, True, 21, 2.33),
    ("a3", True, False, 20, 8.80),
    ("a3", True, False, 21, 9.24),
    ("a3", True, True, 20, 8.40),
    ("a3", True, True, 21, 8.84),
])
def test_paper_colour_duplex(paper, colour, duplex, pages, expected):
    check(expected, pages, 1, paper=paper, colour=colour, duplex=duplex)


# Odd: any truthy value switches an option on, including the string "no".
@pytest.mark.parametrize("options, expected", [
    ({"colour": None}, 1.30),
    ({"colour": "no"}, 4.40),
    ({"duplex": None}, 1.30),
    ({"duplex": "no"}, 1.10),
    ({"staple": None}, 1.30),
    ({"staple": "no"}, 1.40),
])
def test_options_use_truthiness(options, expected):
    check(expected, 20, 1, **options)


# --- bulk discount ----------------------------------------------------------

# Odd: A4 gets the discount above 50 copies, A3 from 50 copies.
# So 51 A4 copies cost less than 50, and 50 A3 copies less than 49.
@pytest.mark.parametrize("paper, colour, copies, expected", [
    ("a4", False, 49, 63.70),
    ("a4", False, 50, 65.00),
    ("a4", False, 51, 59.67),
    ("a4", True, 50, 220.00),
    ("a4", True, 51, 201.96),
    ("a3", False, 49, 127.40),
    ("a3", False, 50, 117.00),
    ("a3", False, 51, 119.34),
    ("a3", True, 49, 431.20),
    ("a3", True, 50, 396.00),
])
def test_bulk_discount_limit(paper, colour, copies, expected):
    check(expected, 20, copies, paper=paper, colour=colour)


# One copy is rounded to cents first, then multiplied by the copies.
@pytest.mark.parametrize("paper, pages, expected", [
    ("a4", 1, 6.30),
    ("a4", 3, 18.00),
    ("a3", 1, 11.70),
    ("a3", 3, 35.10),
])
def test_each_copy_is_rounded_before_multiplying(paper, pages, expected):
    check(expected, pages, 100, paper=paper)


# --- member and staple ------------------------------------------------------

# Odd: students pay full price for staples, staff get 10% off them.
# Odd: a misspelled member type is silently ignored.
@pytest.mark.parametrize("member, staple, expected", [
    (None, False, 65.00),
    (None, True, 66.00),
    ("student", False, 58.50),
    ("student", True, 59.50),
    ("staff", False, 58.50),
    ("staff", True, 59.40),
    ("Student", False, 65.00),
    ("Staff", True, 66.00),
    ("other", False, 65.00),
    ("", True, 66.00),
])
def test_member_and_staple(member, staple, expected):
    check(expected, 100, 10, member=member, staple=staple)


def test_staples_are_charged_per_copy():
    check(1.70, 1, 10, staple=True)


def test_bulk_discount_does_not_apply_to_staples():
    # 390.00 before discount; 10% off, then 60 staples at full price
    check(357.00, 100, 60, staple=True)


# --- rush -------------------------------------------------------------------

# Odd: zero and negative hours are accepted as the most urgent rush.
@pytest.mark.parametrize("rush_hours, expected", [
    (None, 6.50),
    (-1, 9.75),
    (0, 9.75),
    (1.99, 9.75),
    (2, 7.80),
    (2.01, 7.80),
    (23.99, 7.80),
    (24, 6.50),
    (25, 6.50),
])
def test_rush_limits(rush_hours, expected):
    check(expected, 100, 1, rush_hours=rush_hours)


def test_rush_hours_of_wrong_type():
    with pytest.raises(TypeError):
        quote(100, 1, rush_hours="1")


# --- coupon -----------------------------------------------------------------

@pytest.mark.parametrize("coupon, expected", [
    (None, 22.00),
    (0, 22.00),
    (0.0, 22.00),
    ("", 22.00),  # Odd: an empty string is ignored, "1" is an error
    (1, 21.00),
    (21.99, 0.01),
    (22, 0.00),
    (22.01, 0.00),
    (30, 0.00),
    (-1, 23.00),  # Odd: a negative coupon raises the price
])
def test_coupon_on_colour_job(coupon, expected):
    check(expected, 100, 1, colour=True, coupon=coupon)


def test_coupon_of_wrong_type():
    with pytest.raises(TypeError):
        quote(100, 1, coupon="1")


def test_coupon_comes_after_rush():
    check(8.75, 100, 1, rush_hours=1, coupon=1)


# --- minimum charge ---------------------------------------------------------

@pytest.mark.parametrize("pages, expected", [
    (7, 0.50),  # 0.46 before the minimum
    (8, 0.52),
])
def test_minimum_charge_on_black_job(pages, expected):
    check(expected, pages, 1)


@pytest.mark.parametrize("coupon, expected", [
    (5.99, 0.51),
    (6.00, 0.50),
    (6.01, 0.50),
    (6.50, 0.50),
    (7.00, 0.50),  # Odd: a coupon bigger than the bill still leaves 0.50 to pay
])
def test_minimum_charge_applies_after_coupon(coupon, expected):
    check(expected, 100, 1, coupon=coupon)


# Odd: colour jobs have no minimum charge.
@pytest.mark.parametrize("options, expected", [
    ({}, 0.22),
    ({"member": "student"}, 0.20),
    ({"staple": True}, 0.32),
])
def test_no_minimum_charge_on_colour_job(options, expected):
    check(expected, 1, 1, colour=True, **options)


@pytest.mark.parametrize("options", [
    {"member": "student"}, {"member": "staff"}, {"rush_hours": 0},
])
def test_minimum_charge_applies_after_discounts_and_rush(options):
    check(0.50, 1, 1, **options)


# --- everything together ----------------------------------------------------

@pytest.mark.parametrize("options, expected", [
    ({"member": "student", "rush_hours": 1}, 477.85),
    ({"member": "staff", "rush_hours": 12, "paper": "a3", "colour": True,
      "duplex": True}, 2450.92),
])
def test_all_options_combined(options, expected):
    check(expected, 100, 60, staple=True, coupon=5, **options)
