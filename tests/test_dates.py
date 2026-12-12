from datetime import date

import pytest

from fde_practice.dates import parse_date


@pytest.fixture
def test_parse_iso_format() -> None:
    assert parse_date("2026-03-05") == date(2026, 3, 5)
