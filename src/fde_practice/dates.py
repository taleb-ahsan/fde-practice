"""Parse human-written date strings into datetime.date objects."""

from datetime import date, datetime, timedelta

FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%b %d, %Y", "%B %d %Y", "%B %d, %Y"]
RELATIVE = {"today": 0, "tomorrow": 1, "yesterday": -1}


def _today() -> date:
    return date.today()


def parse_date(text: str) -> date:
    cleaned = text.strip().lower()
    if not cleaned:
        raise ValueError("empty date string")
    if cleaned in RELATIVE:
        return _today() + timedelta(days=RELATIVE[cleaned])
    for fmt in FORMATS:
        try:
            return datetime.strptime(cleaned, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unrecognized date: {text!r}")
