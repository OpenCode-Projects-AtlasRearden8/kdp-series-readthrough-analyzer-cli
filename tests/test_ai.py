"""Tests for AI insights (offline: endpoint unreachable)."""

import pytest

from kdp_series_readthrough.ai import draft_insights


def test_draft_insights_offline_raises():
    records = [
        {
            "title": "Book 1",
            "units": 200,
            "read": 4000,
            "readthrough_rate": None,
            "is_drop_off": False,
        },
    ]
    with pytest.raises(RuntimeError, match="unreachable"):
        draft_insights(records)