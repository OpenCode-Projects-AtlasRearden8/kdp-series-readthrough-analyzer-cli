"""Tests for CSV import functionality."""

import io

import pytest

from kdp_series_readthrough.import_csv import load_sales_csv, load_kencp_csv


def test_load_sales_csv_basic():
    csv_data = (
        "Title,Units,Revenue\n"
        "Book 1,150,2250.00\n"
        "Book 2,97,1410.50\n"
    )
    rows = load_sales_csv(io.StringIO(csv_data))
    assert len(rows) == 2
    assert rows[0]["title"] == "Book 1"
    assert rows[0]["units"] == 150
    assert rows[0]["revenue"] == 2250.0
    assert rows[1]["title"] == "Book 2"
    assert rows[1]["units"] == 97
    assert rows[1]["revenue"] == 1410.5


def test_load_sales_csv_missing_title():
    csv_data = "Units,Revenue\n10,50.0"
    with pytest.raises(ValueError, match="missing 'title'"):
        load_sales_csv(io.StringIO(csv_data))


def test_load_sales_csv_missing_units():
    csv_data = "Title,Revenue\nBook 1,50.0"
    with pytest.raises(ValueError, match="missing 'units'"):
        load_sales_csv(io.StringIO(csv_data))


def test_load_kencp_csv_basic():
    csv_data = (
        "Title,KENP Read\n"
        "Book 1,3500\n"
        "Book 2,2800\n"
    )
    rows = load_kencp_csv(io.StringIO(csv_data))
    assert len(rows) == 2
    assert rows[0]["title"] == "Book 1"
    assert rows[0]["read"] == 3500.0
    assert rows[1]["title"] == "Book 2"
    assert rows[1]["read"] == 2800.0


def test_load_kencp_csv_missing_read():
    csv_data = "Title\nBook 1"
    with pytest.raises(ValueError, match="missing 'read'"):
        load_kencp_csv(io.StringIO(csv_data))