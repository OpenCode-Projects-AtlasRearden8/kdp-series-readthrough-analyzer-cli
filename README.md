# kdp-series-readthrough-analyzer

A Python CLI for indie authors to estimate series readthrough and borrow revenue per book from KDP reports. It imports KENP and sales CSVs, computes book-to-book readthrough, flags drop-off points, and exports Markdown/JSON. An optional configurable OpenAI-compatible endpoint (default Ollama) drafts plain-English insights.

This tool replaces fragile spreadsheets used by indie authors who track their serialized books on KDP. It runs entirely locally, needs only the standard library, and produces ready-to-share Markdown or JSON reports.

> This is not financial advice.

## Installation

### Option A — editable install (recommended)

```bash
pip install -e .
```

The package installs as an editable wheel so you can edit source and changes take effect immediately without reinstalling.

### Option B — standalone script

Copy `kdp_series_readthrough/cli.py` into your project and run `python cli.py --sales ...`.

Prerequisites: **Python 3.8+** and **pip**. No third-party packages are required.

## Quick start

Run `kdr --help` to see the full option list.

Example — analyze a two-book series from KDP CSV exports:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --format markdown
```

Example — JSON output:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --format json
```

Example — write the report to a file:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --format markdown --output report.md
```

## Input files

| File | Required columns (case-insensitive, whitespace-tolerant) |
|------|-------------------------------------------------------------|
| Sales CSV (`sales.csv`) | `Title`, `Units` (or `Sales`), `Revenue` (or `Total Sales`) |
| KENP CSV (`kencp.csv`) | `Title`, `KENP Read` (or `Read Pages`, `Total KENP Read`, `Kenp`) |

Example sales CSV:

```csv
Title,Units,Revenue
Book 1,200,3000.00
Book 2,150,2250.50
Book 3,80,1200.00
```

Example KENP CSV:

```csv
Title,KENP Read
Book 1,4000
Book 2,3000
Book 3,1600
```

## Options

- `--sales PATH` – path to KDP Sales CSV (required)
- `--kencp PATH` – path to KDP KENP CSV (required)
- `--series-order "B1,B2,B3"` – comma-separated list of book titles in series order (required)
- `--format {markdown,json}` – output format (default: markdown)
- `--drop-off-threshold FLOAT` – flag a book as drop-off when its read-through ratio vs the previous book is below this value (default: 0.5)
- `--ai` – also draft a plain-English insight via the AI endpoint
- `--ai-endpoint URL` – OpenAI-compatible chat endpoint (default: http://localhost:11434)
- `--output FILE` – write the report to FILE instead of stdout

## Output

- **Markdown**: human-readable table with columns `Title | Units | Read | Readthrough Rate | Drop-off`.
- **JSON**: an object with a single key `books` mapping to an array of objects `{title, units, read, readthrough_rate, is_drop_off}`.

## AI insights

The `--ai` flag sends the computed records to an OpenAI-compatible chat model. By default it uses Ollama at `http://localhost:11434` (the Ollama server running the llama3 model). If the endpoint returns HTTP 404 or any other error, the tool raises `RuntimeError` and exits gracefully, leaving no network traffic behind.

## Contributing

All code lives under the `kdp_series_readthrough/` package. To extend it:

1. Add a new module under `kdp_series_readthrough/`.
2. Add corresponding tests in `tests/`.
3. Update `pyproject.toml` if you change the public API.
4. Run `pytest` to confirm nothing breaks.

No secrets, API keys, or personal data are stored in the repository.

## License

MIT License. See [LICENSE](LICENSE).

## Credits

Built for and with credit to Asdale Dynamics, LLC.

[idea.md](idea.md) — the original quality-gate idea.
[LICENSE](LICENSE) — MIT license text.
[STATUS.md](STATUS.md) — build status and known gaps.
[docs/](docs/) — user guides (see below).
