from datetime import date

import pytest

from fde_practice import dates
from fde_practice.dates import parse_date

# FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%b %d, %Y", "%B %d %Y", "%B %d, %Y"]

@pytest.mark.parametrize("input_date",
    ["2026-03-05", "03/05/2026", "03/05/26", "Mar 05, 2026", "March 05 2026", "March 05, 2026"])
def test_parse_different_formats(input_date: str) -> None:
    assert parse_date(input_date) == date(2026, 3, 5)

@pytest.mark.parametrize("word, expected_date",
    [("today", date(2026, 3, 5)), ("yesterday", date(2026, 3, 4)), ("tomorrow", date(2026, 3, 6))])
def test_relative_dates(word: str, expected_date: date, monkeypatch:pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(dates, "_today", lambda: date(2026, 3, 5))
    assert parse_date(word) == expected_date

@pytest.mark.parametrize("input",
    ["", "    ", "random_text"])
def test_bad_input(input: str) -> None:
    with pytest.raises(ValueError):
        parse_date(input)
