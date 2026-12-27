"""Read spreadsheets (CSV files) with sample info"""

import csv
from dataclasses import dataclass
from fde_practice.models import Sample

@dataclass
class ParseResult:
    

def clean_headers(headers: list[str]) -> list[str]:
    return [e.strip().lower().replace(" ", "_").replace("-", "_") for e in headers]

def parse_samples(csv_path: str) -> ParseResult:
    for encoding in ['utf-8-sig', 'cp1252', 'latin-1']:
        try:
            with open(csv_path, encoding=encoding) as f:
                reader = csv.DictReader(f)
                reader.fieldnames = clean_headers(reader.fieldnames)

        except UnicodeEncodeError: