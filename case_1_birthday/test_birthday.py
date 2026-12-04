from datetime import date

import pytest

from birthday import calculate_age, is_leap_year, render_date, weekday_name


def test_weekday_name() -> None:
    assert weekday_name(date(2000, 1, 1)) == "суббота"


@pytest.mark.parametrize(
    ("year", "expected"),
    [(2000, True), (2024, True), (1900, False), (2023, False)],
)
def test_is_leap_year(year: int, expected: bool) -> None:
    assert is_leap_year(year) is expected


def test_calculate_age_after_birthday() -> None:
    assert calculate_age(date(2000, 5, 10), date(2026, 6, 1)) == 26


def test_calculate_age_before_birthday() -> None:
    assert calculate_age(date(2000, 12, 10), date(2026, 6, 1)) == 25


def test_future_date_is_rejected() -> None:
    with pytest.raises(ValueError):
        calculate_age(date(2030, 1, 1), date(2026, 1, 1))


def test_render_date_has_five_rows() -> None:
    result = render_date(date(2001, 2, 3))
    assert len(result.splitlines()) == 5
    assert "*" in result
