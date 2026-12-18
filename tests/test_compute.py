"""Tests for readthrough computation."""

import pytest

from kdp_series_readthrough.compute import compute_readthrough


def test_compute_readthrough_basic():
    sales = [
        {"title": "Book 1", "units": 200, "revenue": 3000.0},
        {"title": "Book 2", "units": 150, "revenue": 2250.0},
        {"title": "Book 3", "units": 80, "revenue": 1200.0},
    ]
    kencp = [
        {"title": "Book 1", "read": 4000},
        {"title": "Book 2", "read": 3000},
        {"title": "Book 3", "read": 1600},
    ]
    records = compute_readthrough(
        sales, kencp, ["Book 1", "Book 2", "Book 3"], drop_off_threshold=0.5
    )
    assert records[0]["title"] == "Book 1"
    assert records[0]["readthrough_rate"] is None
    assert records[0]["is_drop_off"] is False
    assert records[1]["readthrough_rate"] == 0.75
    assert records[1]["is_drop_off"] is False
    assert records[2]["readthrough_rate"] == round(80 / 150, 4)
    assert records[2]["is_drop_off"] is False


def test_compute_readthrough_drop_off():
    sales = [
        {"title": "Book 1", "units": 200, "revenue": 3000.0},
        {"title": "Book 2", "units": 50, "revenue": 750.0},
    ]
    kencp = [
        {"title": "Book 1", "read": 4000},
        {"title": "Book 2", "read": 1000},
    ]
    records = compute_readthrough(
        sales, kencp, ["Book 1", "Book 2"], drop_off_threshold=0.5
    )
    assert records[1]["readthrough_rate"] == 0.25
    assert records[1]["is_drop_off"] is True


def test_compute_readthrough_missing_title():
    sales = [
        {"title": "Book 1", "units": 200, "revenue": 3000.0},
        {"title": "Book 2", "units": 150, "revenue": 2250.0},
    ]
    kencp = [{"title": "Book 2", "read": 3000}]
    with pytest.raises(ValueError, match="not found in KENP data"):
        compute_readthrough(sales, kencp, ["Book 1", "Book 2"])