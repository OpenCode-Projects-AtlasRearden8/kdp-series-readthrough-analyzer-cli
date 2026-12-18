"""Book-to-book readthrough computation and drop-off flagging."""

from typing import List, Dict


def compute_readthrough(
    sales: List[Dict],
    kencp: List[Dict],
    series_order: List[str],
    drop_off_threshold: float = 0.5,
) -> List[Dict]:
    """
    Return one dict per book in series_order:
      title, units, read, readthrough_rate, is_drop_off.
    readthrough_rate = units[curr] / units[prev] (for curr after prev).
    is_drop_off = True if readthrough_rate is not None and readthrough_rate < drop_off_threshold.
    """
    title_to_units = {rec["title"]: rec["units"] for rec in sales}
    title_to_read = {rec["title"]: rec["read"] for rec in kencp}

    results = []
    for idx, title in enumerate(series_order):
        u = title_to_units.get(title)
        r = title_to_read.get(title)
        if u is None:
            raise ValueError(f"Title '{title}' not found in sales data.")
        if r is None:
            raise ValueError(f"Title '{title}' not found in KENP data.")
        if u <= 0:
            raise ValueError(f"Units for '{title}' must be positive.")
        if idx == 0:
            rate = None
            drop = False
        else:
            prev_title = series_order[idx - 1]
            prev_u = title_to_units[prev_title]
            if prev_u > 0:
                rate = u / prev_u
            else:
                rate = None
            drop = bool(rate is not None and rate < drop_off_threshold)
        results.append({
            "title": title,
            "units": u,
            "read": r,
            "readthrough_rate": round(rate, 4) if rate is not None else None,
            "is_drop_off": drop,
        })
    return results