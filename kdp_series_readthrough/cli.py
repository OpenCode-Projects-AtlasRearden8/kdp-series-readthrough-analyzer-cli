#!/usr/bin/env python3
"""Command-line interface for kdp-series-readthrough-analyzer."""

import argparse
import sys
from pathlib import Path

from . import __version__
from .import_csv import load_sales_csv, load_kencp_csv
from .compute import compute_readthrough
from .export import to_markdown, to_json
from .ai import draft_insights


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="kdr",
        description="Estimate series readthrough and borrow revenue per book from KDP reports.",
    )
    parser.add_argument(
        "--sales", required=True, help="Path to KDP Sales CSV (columns: Title, Units, Revenue)"
    )
    parser.add_argument(
        "--kencp", required=True, help="Path to KDP KENP CSV (columns: Title, KENP Read)"
    )
    parser.add_argument(
        "--series-order",
        required=True,
        help="Comma-separated list of book titles in order (e.g., Book 1,Book 2,Book 3)",
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format (default: markdown)",
    )
    parser.add_argument(
        "--drop-off-threshold",
        type=float,
        default=0.5,
        help="Readthrough threshold below which a book is flagged as drop-off (default: 0.5)",
    )
    parser.add_argument(
        "--ai", action="store_true", help="Draft plain-English insights via optional OpenAI-compatible endpoint (default Ollama)"
    )
    parser.add_argument(
        "--ai-endpoint",
        default="http://localhost:11434",
        help="OpenAI-compatible chat endpoint (default: http://localhost:11434)",
    )
    parser.add_argument(
        "--output", metavar="FILE", help="Write output to FILE instead of stdout"
    )
    args = parser.parse_args(argv)

    sales = load_sales_csv(args.sales)
    kencp = load_kencp_csv(args.kencp)

    series_order = [t.strip() for t in args.series_order.split(",")]

    records = compute_readthrough(sales, kencp, series_order, args.drop_off_threshold)

    if args.format == "markdown":
        text = to_markdown(records)
    else:
        text = to_json(records)

    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(text)

    if args.ai:
        try:
            insight = draft_insights(records, endpoint=args.ai_endpoint)
            print(f"\n--- AI Draft Insight ---\n{insight}")
        except Exception as exc:
            print(
                f"\nAI insight could not be generated: {exc}",
                file=sys.stderr,
            )


if __name__ == "__main__":
    main()