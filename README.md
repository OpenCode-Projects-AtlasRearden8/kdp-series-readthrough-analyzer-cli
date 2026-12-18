# kdp-series-readthrough-analyzer

A Python CLI for indie authors to estimate series readthrough and borrow revenue per book from KDP reports. It imports KENP and sales CSVs, computes book-to-book readthrough, flags drop-off points, and exports Markdown/JSON. An optional configurable OpenAI-compatible endpoint (default Ollama) drafts plain-English insights.

This is not financial advice.

## Installation

```bash
pip install -e .
```

This installs the `kdr` command-line tool and the Python package. Python 3.8+ is required. No third-party dependencies are needed.

## Usage

Copy-paste commands:

```bash
# Analyze a two-book series from KDP CSV exports
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --format markdown
```

Outputs a Markdown table to stdout. Use `--format json` for JSON output:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --format json
```

Use `--output FILE` to write the report to a file:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --format markdown --output report.md
```

Customize the drop-off threshold (default: 0.5):

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --drop-off-threshold 0.6
```

Draft plain-English insights via an OpenAI-compatible endpoint (default: Ollama at http://localhost:11434):

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --ai
```

Use a different endpoint with `--ai-endpoint`:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --ai --ai-endpoint http://localhost:8080/v1
```

## Input files

The sales CSV must contain a `Title` column, a `Units` column (or `Sales`), and a `Revenue` column (or `Total Sales`). The KENP CSV must contain a `Title` column and a `KENP Read` column (or `Read Pages`). Column matching is case-insensitive and tolerant of whitespace.

Example sales CSV (`sales.csv`):

```csv
Title,Units,Revenue
Book 1,200,3000.00
Book 2,150,2250.50
Book 3,80,1200.00
```

Example KENP CSV (`kencp.csv`):

```csv
Title,KENP Read
Book 1,4000
Book 2,3000
Book 3,1600
```

## Options

- `--sales PATH`: path to the KDP Sales CSV (required)
- `--kencp PATH`: path to the KDP KENP CSV (required)
- `--series-order "B1,B2,B3"`: comma-separated book titles in series order (required)
- `--format {markdown,json}`: output format (default: markdown)
- `--drop-off-threshold FLOAT`: flag a book as drop-off when its read-through ratio vs the previous book is below this value (default: 0.5)
- `--ai`: also draft a plain-English insight via the AI endpoint
- `--ai-endpoint URL`: OpenAI-compatible chat endpoint (default: http://localhost:11434)
- `--output FILE`: write the report to FILE instead of stdout

## License

MIT License. See [LICENSE](LICENSE).

## Credits

Built for and with credit to Asdale Dynamics, LLC.
