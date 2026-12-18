"""CSV import helpers for KDP Sales and KENP reports."""

import csv
import io
from typing import Dict, List, Union

ALIASES = {
    "title": {"title", "product", "book"},
    "units": {"units", "unit sales", "sales"},
    "revenue": {"revenue", "total sales", "total revenue"},
    "read": {"kenp read", "read pages", "total kpen read", "kenp", "read"},
}

def _normalize_header(header: str) -> str:
    return header.strip().lower()

def _open_csv_source(path_or_file: Union[str, io.IOBase]) -> tuple:
    """Return (file, should_close). Accepts a path string or a file-like object."""
    if isinstance(path_or_file, str):
        f = open(path_or_file, newline="", encoding="utf-8-sig")
        return f, True
    return path_or_file, False

def load_sales_csv(path_or_file: Union[str, io.IOBase]) -> List[Dict]:
    """
    Return list of dicts: {'title':..., 'units':int, 'revenue':float}.
    Accepts a path string or a file-like object (opened in text mode).
    """
    f, should_close = _open_csv_source(path_or_file)
    rows = []
    try:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"{path_or_file}: empty CSV")
        headers = [_normalize_header(h) for h in reader.fieldnames]
        title_idx = None
        units_idx = None
        rev_idx = None
        for idx, h in enumerate(headers):
            if h == "title":
                title_idx = idx
            elif h in ALIASES["units"]:
                units_idx = idx
            elif h in ALIASES["revenue"]:
                rev_idx = idx
        if title_idx is None:
            raise ValueError(f"{path_or_file}: missing 'title' column (found: {headers})")
        if units_idx is None:
            raise ValueError(f"{path_or_file}: missing 'units' column (found: {headers})")
        if rev_idx is None:
            raise ValueError(f"{path_or_file}: missing 'revenue' column (found: {headers})")
        for row in reader:
            record = {}
            record["title"] = row[reader.fieldnames[title_idx]].strip()
            record["units"] = int(row[reader.fieldnames[units_idx]].strip() or 0)
            record["revenue"] = float(row[reader.fieldnames[rev_idx]].strip() or 0.0)
            rows.append(record)
    finally:
        if should_close:
            f.close()
    return rows

def load_kencp_csv(path_or_file: Union[str, io.IOBase]) -> List[Dict]:
    """
    Return list of dicts: {'title':..., 'read':int/float}.
    Accepts a path string or a file-like object (opened in text mode).
    """
    f, should_close = _open_csv_source(path_or_file)
    rows = []
    try:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"{path_or_file}: empty CSV")
        headers = [_normalize_header(h) for h in reader.fieldnames]
        title_idx = None
        read_idx = None
        for idx, h in enumerate(headers):
            if h == "title":
                title_idx = idx
            elif h in ALIASES["read"]:
                read_idx = idx
        if title_idx is None:
            raise ValueError(f"{path_or_file}: missing 'title' column (found: {headers})")
        if read_idx is None:
            raise ValueError(f"{path_or_file}: missing 'read' column (found: {headers})")
        for row in reader:
            record = {}
            record["title"] = row[reader.fieldnames[title_idx]].strip()
            record["read"] = float(row[reader.fieldnames[read_idx]].strip() or 0.0)
            rows.append(record)
    finally:
        if should_close:
            f.close()
    return rows