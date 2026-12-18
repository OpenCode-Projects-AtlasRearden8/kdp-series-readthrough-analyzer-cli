# Getting Started

Welcome to `kdp-series-readthrough-analyzer`, the Python command-line tool that replaces fragile spreadsheets for tracking how many readers move from one book in a series to the next. This guide walks you through installation, verification, and your first successful run — no prior command-line experience required.

## Who this is for

This tool is for indie authors selling serialized books on Kindle Direct Publishing (KDP), especially those using Kindle Unlimited and KENP pages read. KDP's own dashboard shows aggregate sales per title, but it does not tell you the book-to-book read-through rate — for example, "out of 200 people who bought Book 1, how many went on to buy Book 2?" — nor does it flag when interest falls off between Book 2 and Book 3. `kdp-series-readthrough-analyzer` answers those questions automatically.

## Prerequisites

- **Python 3.8 or newer** (tested with Python 3.13.5, but any recent 3.x release works).
- **pip** (the Python package installer, usually bundled with Python).
- **No third-party packages are needed** — the tool uses only the Python standard library (`csv`, `json`, `urllib`, `pathlib`, `typing`). If you have an isolated Python environment (e.g., minimal Docker image), make sure those modules are available; they are part of the core distribution.

If you do not know whether Python is installed, open a terminal and run:

```bash
python --version
```

If you see a version like `3.13.5`, you are ready to proceed. If the command is not found, install Python from https://www.python.org/downloads/ and ensure `pip` is also installed.

## Install the tool

From inside the project folder, run:

```bash
pip install -e .
```

The `-e` flag means an editable install: you can edit the source code under `kdp_series_readthrough/` and the changes take effect immediately without reinstalling. This is ideal for active development.

After install, the `kdr` command becomes available in your terminal. Verify it with:

```bash
kdr --help
```

You should see a list of flags such as `--sales`, `--kencp`, `--series-order`, `--format`, `--drop-off-threshold`, `--ai`, `--ai-endpoint`, and `--output`. If the command is not found, double-check that the installation succeeded and that your shell's PATH includes the `.venv/bin` directory (or wherever `pip` placed the script).

## Prepare your KDP CSV files

KDP does not publish a single combined report. You download two separate CSV files from the KDP dashboard, one for sales and one for KENP (Kindle Edition Normalized Pages) reads:

1. **Sales CSV** (`sales.csv`) — contains copies sold (units) and gross revenue per title.
2. **KENP CSV** (`kencp.csv`) — contains Kindle Edition Normalized Pages read per title. This metric shows how many pages readers consumed through Kindle Unlimited or paid reads.

Your sales CSV must include at minimum a `Title` column, a column for units sold (the tool accepts `Units` or the synonym `Sales`), and a column for total revenue (accepted synonyms: `Revenue`, `Total Sales`). Your KENP CSV must include at minimum a `Title` column and a column for pages read (accepted synonyms: `KENP Read`, `Read Pages`, `Total KENP Read`, `Kenp`).

The tool normalizes headers case-insensitively and trims surrounding whitespace, so `TITLE`, ` Title `, and `title` all match. This tolerance is intentional: KDP sometimes changes column labels in dashboard exports, and you should not have to hand-edit every file.

### Example sales CSV

```csv
Title,Units,Revenue
Book 1,200,3000.00
Book 2,150,2250.50
Book 3,80,1200.00
```

### Example KENP CSV

```csv
Title,KENP Read
Book 1,4000
Book 2,3000
Book 3,1600
```

Save both files into your project folder. They do **not** need to be in any particular order beyond what you specify via `--series-order`.

## Your first run

Assuming `sales.csv` and `kencp.csv` are present, run:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format markdown
```

You will see output like:

```markdown
# Series Readthrough Report

| Title | Units | Read | Readthrough Rate | Drop-off |
|-------|-------|------|------------------|----------|
| Book 1 | 200 | 4000.0 | N/A | No |
| Book 2 | 150 | 3000.0 | 75.00% | No |
| Book 3 | 80 | 1600.0 | 53.33% | No |
```

### What each column means

| Column | Meaning |
|--------|---------|
| **Title** | The book title exactly as it appears in your CSV. |
| **Units** | Copies sold for that book (from the Sales CSV). |
| **Read** | KENP pages read for that book (from the KENP CSV). |
| **Readthrough Rate** | The ratio of this book's units to the **previous** book's units in the order you specified. Book 1 has no previous book, so the rate is `N/A`. |
| **Drop-off** | `Yes` when the read-through rate is below the configured threshold (default `0.5`, meaning 50%). Otherwise `No`. |

### Changing the drop-off threshold

By default any read-through rate below 50% flags a drop-off. If you want a stricter or looser threshold, use `--drop-off-threshold`:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --drop-off-threshold 0.6
```

Now Book 3 falls below 60% (53.33%) and is flagged as a drop-off point:

```markdown
| Book 3 | 80 | 1600.0 | 53.33% | Yes |
```

### Save a report to a file

By default the report prints to your terminal. Write it to a file instead:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format markdown --output report.md
```

Or to JSON:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format json --output report.json
```

The `--output` flag simply redirects the printed output into the named file, so you can version-control it, share it on GitHub, or open it in any markdown viewer.

## Common error messages and how to fix them

- **`ValueError: missing 'title' column (found: [...])`** — your CSV header does not include a `Title` column or a recognized synonym (`Title`, `title`, `TITLE` all work). Check the first line of your CSV file and correct the header spelling.

- **`ValueError: missing 'units' column ...`** — same issue for the sales CSV; the column that holds copy numbers must be named something the tool recognizes (`Units` or `Sales`).

- **`ValueError: Title 'Book X' not found in sales data.`** — a title you listed in `--series-order` does not appear in your Sales CSV. Double-check spelling and capitalization, or make sure the CSV file was saved with UTF-8 encoding.

- **`TypeError: expected str, bytes or os.PathLike object, not StringIO`** — you passed a Python file object to the CLI instead of a path string. Always use the command-line form: `--sales sales.csv`, not a variable holding an open file.

- **`HTTP Error 404` when using `--ai`** — Ollama is not running on the default localhost:11434. Start Ollama, or provide a different `--ai-endpoint`.

## Where this fits in the project

The rest of the documentation explains the full feature set and source details:

- **[Usage Guide](usage-guide.md)** — detailed flag reference and output formats.
- **[AI Insights Guide](ai-insights.md)** — how the optional OpenAI-compatible insight drafting works.
- **[README.md](README.md)** — project overview and quick reference.
- **[LICENSE](LICENSE)** — MIT license text.

## Troubleshooting checklist

1. Verify Python ≥3.8 and pip available.
2. Run `pip install -e .` from the project root.
3. Ensure `sales.csv` and `kencp.csv` are UTF-8 CSVs with the required headers.
4. Use `--series-order "Book 1,Book 2,Book 3"` matching the titles exactly (case-insensitive, but no extra spaces).
5. Run `kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3"` and check the Markdown table.
6. If `--ai` is needed, start Ollama (`ollama serve`) or set `--ai-endpoint` to a reachable URL.

Happy publishing, and may your read-through stay high!
