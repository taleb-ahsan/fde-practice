"""Read spreadsheets (CSV files) with sample info"""

import csv
from fde_practice.models import Sample

class ParseResult:


def clean_headers(headers: list) -> list[str]:

def parse_samples(csv_path: str) -> ParseResult:
    for encoding in ['utf-8-sig', 'cp1252', 'latin-1']:
        try:
            with open(csv_path, encoding=encoding) as f:
                reader = csv.DictReader(f)
                reader.fieldnames = clean_headers(reader.fieldnames)

        except UnicodeEncodeError: