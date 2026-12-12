"""Strict UTF-8 input shared by the offline SEO checks."""

import csv
from pathlib import Path


def records(path: Path, fields: tuple[str, ...]):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, [])
        if len(header) != len(fields) or set(header) != set(fields):
            raise ValueError(f"{path.name} requires columns {', '.join(fields)}")
        found = False
        for row in reader:
            if len(row) != len(fields):
                raise ValueError(f"{path.name} line {reader.line_num} has the wrong number of fields")
            found = True
            yield dict(zip(header, (value.strip() for value in row)))
        if not found:
            raise ValueError(f"{path.name} contains no data")
