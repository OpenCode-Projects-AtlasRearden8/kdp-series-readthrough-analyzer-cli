"""Optional plain-English insight drafting via an OpenAI-compatible endpoint."""

import json
import urllib.request
import urllib.error
from typing import List, Dict

DEFAULT_ENDPOINT = "http://localhost:11434"
MODEL = "llama3"


def draft_insights(
    records: List[Dict],
    endpoint: str = DEFAULT_ENDPOINT,
    model: str = MODEL,
) -> str:
    lines = []
    for r in records:
        rate = r["readthrough_rate"]
        if rate is None:
            rate_str = "N/A"
        else:
            rate_str = f"{rate:.1%}"
        lines.append(
            f"- Book: {r['title']}\n"
            f"  Units sold: {r['units']}\n"
            f"  KENP read: {r['read']}\n"
            f"  Read-through vs previous book: {rate_str}"
        )
    prompt = (
        "You are a friendly writing coach for indie authors. "
        "Based on these KDP series metrics, draft a short, plain-English insight for the author. "
        "Keep it warm, step-by-step, never condescending, and avoid jargon. "
        "Present 2-3 bullet points or a short paragraph.\n\n"
        + "\n".join(lines)
    )
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a friendly writing coach for indie authors."},
            {"role": "user", "content": prompt},
        ],
    }
    payload = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        endpoint.rstrip("/") + "/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            return data.get("message", {}).get("content", "")
    except urllib.error.URLError as e:
        raise RuntimeError(f"AI insight endpoint unreachable ({endpoint}): {e}") from e