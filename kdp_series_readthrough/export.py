"""Markdown and JSON export functions."""

import json
from pathlib import Path
from typing import List, Dict


def to_markdown(records: List[Dict]) -> str:
    lines = ["# Series Readthrough Report", ""]
    lines.append("| Title | Units | Read | Readthrough Rate | Drop-off |")
    lines.append("|-------|-------|------|------------------|----------|")
    for rec in records:
        rate = rec["readthrough_rate"]
        if rate is None:
            rate_str = "N/A"
        else:
            rate_str = f"{rate:.2%}"
        drop = "Yes" if rec["is_drop_off"] else "No"
        lines.append(f"| {rec['title']} | {rec['units']} | {rec['read']} | {rate_str} | {drop} |")
    return "\n".join(lines)


def to_json(records: List[Dict]) -> str:
    out = {"books": records}
    return json.dumps(out, indent=2, ensure_ascii=False)