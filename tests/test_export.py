"""Tests for markdown and JSON export."""

import json

from kdp_series_readthrough.export import to_markdown, to_json


def test_to_markdown():
    records = [
        {"title": "Book 1", "units": 200, "read": 4000, "readthrough_rate": None, "is_drop_off": False},
        {"title": "Book 2", "units": 150, "read": 3000, "readthrough_rate": 0.75, "is_drop_off": False},
    ]
    md = to_markdown(records)
    assert "# Series Readthrough Report" in md
    assert "| Title | Units | Read | Readthrough Rate | Drop-off |" in md
    assert "| Book 1 | 200 | 4000 | N/A | No |" in md
    assert "| Book 2 | 150 | 3000 | 75.00% | No |" in md


def test_to_json():
    records = [
        {"title": "Book 1", "units": 200, "read": 4000, "readthrough_rate": None, "is_drop_off": False},
        {"title": "Book 2", "units": 150, "read": 3000, "readthrough_rate": 0.75, "is_drop_off": False},
    ]
    j = to_json(records)
    data = json.loads(j)
    assert len(data["books"]) == 2
    assert data["books"][0]["title"] == "Book 1"
    assert data["books"][1]["readthrough_rate"] == 0.75