# Usage Guide

This guide explains every `kdr` flag, both output formats, edge cases, and worked examples. It is written for readers who prefer step-by-step instructions over jargon.

## Full flag reference

| Flag | Meaning | Default | Example |
|------|---------|---------|---------|
| `--sales PATH` | Path to KDP Sales CSV | required | `--sales sales.csv` |
| `--kencp PATH` | Path to KDP KENP CSV | required | `--kencp kencp.csv` |
| `--series-order "..."` | Comma-separated book titles in series order | required | `"Book 1,Book 2,Book 3"` |
| `--format {markdown,json}` | Output format | `markdown` | `--format json` |
| `--drop-off-threshold FLOAT` | Read-through rate below which a book is flagged as drop-off | `0.5` | `--drop-off-threshold 0.6` |
| `--ai` | Draft plain-English insights via the AI endpoint | off | `--ai` |
| `--ai-endpoint URL` | OpenAI-compatible chat endpoint | `http://localhost:11434` | `--ai-endpoint http://localhost:8080/v1/chat/completions` |
| `--output FILE` | Write report to FILE instead of stdout | none | `--output out.json` |

## Output formats

### Markdown (default)

Prints a pipe table with columns `Title | Units | Read | Readthrough Rate | Drop-off`. The first book always shows `N/A` for readthrough rate and `No` for drop-off. Subsequent books display the computed rate as a percentage rounded to two decimal places, and `Yes` or `No` for the drop-off flag.

Example output:

```markdown
# Series Readthrough Report

| Title | Units | Read | Readthrough Rate | Drop-off |
|-------|-------|------|------------------|----------|
| Book 1 | 200 | 4000.0 | N/A | No |
| Book 2 | 150 | 3000.0 | 75.00% | No |
| Book 3 | 80 | 1600.0 | 53.33% | Yes |
```

### JSON

Prints a single JSON object with a top-level key `books` whose value is an array of objects:

```json
{
  "books": [
    {"title": "Book 1", "units": 200, "read": 4000.0, "readthrough_rate": null, "is_drop_off": false},
    {"title": "Book 2", "units": 150, "read": 3000.0, "readthrough_rate": 0.75, "is_drop_off": false},
    {"title": "Book 3", "units": 80, "read": 1600.0, "readthrough_rate": 0.5333, "is_drop_off": true}
  ]
}
```

The JSON format is useful for downstream scripts, data pipelines, or feeding other tools.

## Edge cases and error handling

- **First book has no previous book**: The readthrough rate for Book 1 is always `N/A` and it is never flagged as a drop-off, because there is nothing to compare against.
- **Zero or negative units**: The computation raises `ValueError` with a clear message. This prevents meaningless ratios.
- **Missing columns in CSV**: If the Sales CSV lacks a column the tool expects (`Title`, `Units`/`Sales`, `Revenue`/`Total Sales`), or the KENP CSV lacks `Title` and `KENP Read`/`Read Pages`, the tool raises `ValueError` listing the headers actually found in the file.
- **Title not found in one of the CSVs**: If a title appears in `--series-order` but is absent from the Sales CSV or the KENP CSV, the tool raises `ValueError` naming the missing title and the data source.
- **`--ai` with unreachable endpoint**: The AI call is wrapped in a `try/except`. If the endpoint returns HTTP 404, connection refused, timeout, or sends back non-JSON, the CLI catches the exception, prints a clear message to stderr, and exits cleanly:

  ```
  AI insight could not be generated: AI insight endpoint unreachable (http://localhost:11434): HTTP Error 404: Not Found
  ```

  No keys are leaked, no partial data is sent, and no background threads are left running.

- **Case-insensitive column matching**: Headers such as `TITLE`, ` title `, and `title` are all accepted. Whitespace around the header name is trimmed. This means you can have KDP exports with slightly different column names and still use the tool without hand-editing the files.

## Worked examples

### Baseline analysis — default threshold 0.5

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3"
```

Produces a Markdown table where Book 2's read-through rate is 75% (150/200) and Book 3's is 53.33% (80/150). Neither falls below 50%, so no drop-off flags.

### Stricter threshold — flag at 60%

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --drop-off-threshold 0.6
```

Now Book 3 falls below 60% and is flagged:

```markdown
| Book 3 | 80 | 1600.0 | 53.33% | Yes |
```

### JSON output for downstream scripts

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format json --output series.json
```

`series.json` will contain the JSON object shown above, which you can `import json; data = json.load(open('series.json'))` in any Python script.

### Custom AI endpoint

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" \
    --ai --ai-endpoint http://localhost:8080/v1/chat/completions
```

If the endpoint at port 8080 is reachable and hosts a chat model, you will see an "AI Draft Insight" section printed after the table. If not, you'll see the usual `RuntimeError` message.

## Interpreting the read-through rate

The read-through rate for book *N* is defined as:

```
readthrough(N) = units_sold(N) / units_sold(N - 1)
```

So if Book 2 sold 150 copies and Book 1 sold 200 copies, the rate is 150 / 200 = 0.75 (75%). A rate of 1.0 means every buyer of the earlier book also bought the later book; a rate below 1.0 means some readers stop after the earlier book.

The tool does not assume the series order; you decide it via `--series-order`. Titles are matched by exact string equality (after stripping surrounding whitespace), so make sure the titles in `--series-order` match the `Title` column values exactly.

## Related files

- [README.md](README.md) — project overview and installation.
- [getting-started.md](getting-started.md) — first-time setup walkthrough.
- [ai-insights.md](ai-insights.md) — optional AI insight drafting in narrative form.
- [LICENSE](LICENSE) — MIT license text.

## Quick reference checklist

| Goal | Command |
|------|---------|
| See all options | `kdr --help` |
| Basic Markdown report | `kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3"` |
| JSON output | `kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format json` |
| Change drop-off threshold | `kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --drop-off-threshold 0.6` |
| Draft AI insight (Ollama default) | `kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --ai` |
| Custom AI endpoint | `kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --ai --ai-endpoint http://...` |
| Write to file | `kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format markdown --output report.md` |
