"""Read spreadsheets (CSV files) with sample info
 Still to build from the spec:
  1. Missing required columns. Right now, a file without a collected_on column gives you one error per
     row, when it should fail the whole file once with InvalidFileError.
  2. Dates. 12/09/2026 and 9 Dec 2026 will fail validation. Pydantic only reads ISO dates like
     2026-12-09. Your dates.py from session 1 is relevant.
  3. Duplicate sample_ids: keep the first, report the rest.
  4. Test CSVs in tests/data/, one per case, with tests for each.
"""

import csv
from collections.abc import Sequence
from dataclasses import dataclass
from fde_practice.models import Sample
from pydantic import ValidationError

class InvalidFileError(ValueError):
    """The file as a whole can't be parsed."""

@dataclass
class RowError:
    row: int
    reason: str

@dataclass
class ParseResult:
    samples: list[Sample]
    errors: list[RowError]

def clean_headers(headers: Sequence[str]) -> list[str]:
    return [e.strip().lower().replace(" ", "_").replace("-", "_") for e in headers]

def parse_samples(csv_path: str) -> ParseResult:
    for encoding in ['utf-8-sig', 'cp1252', 'latin-1']:
        try:
            with open(csv_path, encoding=encoding) as f:
                reader = csv.DictReader(f)
                samples: list[Sample] = []
                errors: list[RowError] = []
                if reader.fieldnames is None:
                    raise InvalidFileError("Empty")
                reader.fieldnames = clean_headers(reader.fieldnames)

                for i, row in enumerate(reader, start=2):
                    try:
                        samples.append(Sample.model_validate(row))
                    except ValidationError as e:
                        errors.append(RowError(row=i, reason=str(e)))
        except UnicodeDecodeError:
            continue

        return ParseResult(samples=samples, errors=errors)
    raise InvalidFileError("Could not discern encoding.")