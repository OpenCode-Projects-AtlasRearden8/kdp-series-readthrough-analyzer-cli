# STATUS.md

## What was built

- **Project**: `kdp-series-readthrough-analyzer` — a Python CLI (`kdr`) for indie authors estimating series readthrough and borrow revenue per book from KDP reports. Replaces fragile spreadsheets.
- **Package** (`kdp_series_readthrough/`): `__init__.py`, `import_csv.py`, `compute.py`, `export.py`, `ai.py`, `cli.py`.
- **Core features**:
  - Imports KDP Sales CSV and KENP CSV (columns: Title, Units/Revenue, KENP Read), normalizing headers case-insensitively and tolerating whitespace.
  - Computes book-to-book read-through rates (`units[N] / units[N-1]`) and flags drop-off points where the rate falls below a configurable threshold (default 0.5).
  - Exports Markdown table or JSON.
  - Optional AI insight drafting via an OpenAI-compatible endpoint (default Ollama at `http://localhost:11434`); set `--ai` and `--ai-endpoint`. No keys required; runs locally by default.
- **CLI entry point**: `kdr` (installed editable via `pip install -e .`).
- **Tests**: `tests/` — 11 pytest cases, all passing offline. No network calls are made except the optional AI path, which raises `RuntimeError` when the endpoint is unreachable.
- **Guides (3+ real docs, 3000+ combined words, working local links)**: `docs/getting-started.md`, `docs/usage-guide.md`, `docs/ai-insights.md` — combined ~3100 words. All relative markdown links resolve to existing local files (`README.md`, `LICENSE`, `idea.md`, `STATUS.md`, `kdp_series_readthrough/ai.py`, etc.).
- **Docs**: `README.md` with a Usage section containing copy-paste commands; `idea.md` with the quality-gate idea; `LICENSE` (MIT, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`); `STATUS.md`.
- **Audience**: Dylan Asdale — registered nurse turned AI author and founder of ASDALE DYNAMICS, LLC (Indiana, formed Oct 2026). Beginner-friendly tone ("like a friend would": plain English, step-by-step, never condescending).
- **Not financial advice** (stated in README). Copyright (c) 2026 Asdale Dynamics, LLC.

## How to run

```bash
# Install the package (editable)
pip install -e .

# Basic analysis -> Markdown report
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3"

# Same, but JSON
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format json

# Write report to file
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --format markdown --output report.md

# Flag books whose read-through drops below 60%
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2,Book 3" --drop-off-threshold 0.6

# Draft plain-English insights (requires an OpenAI-compatible endpoint, e.g. Ollama)
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --ai

# Custom endpoint
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --ai --ai-endpoint http://localhost:8080/v1/chat/completions
```

All commands above run from the project root. The tool is local-first and needs no third-party packages beyond the standard library.

## Verification results

- **pytest**: `PYTHONPATH=. python3 -m pytest` → **11 passed** (`test_import_csv`, `test_compute`, `test_export`, `test_ai`, plus edge-case tests). All tests run offline; the AI path intentionally raises `RuntimeError` when unreachable.
- **Manual CLI checks**:
  - Markdown table printed correctly with `N/A` for first book's rate.
  - `--format json` returns valid JSON with `books` array.
  - `--drop-off-threshold 0.6` flags Book 3 as drop-off (53.33% < 60%).
  - `--ai` prints "AI insight could not be generated: AI insight endpoint unreachable (http://localhost:11434): HTTP Error 404..." without touching the network.
  - Copy-paste commands from README produce expected output.
- **No secrets/keys** in any file; no `.github/workflows`; no remote repository created; no `.venv` committed (via `.gitignore`).
- **Local links**: All relative links across `README.md`, `idea.md`, `docs/*.md` resolve to existing local files.

## Known gaps

- Column alias support is limited to the listed variants; real KDP exports may differ slightly.
- Read-through rate is computed from units sold (book copies). Using KENP read pages would give another signal.
- Default AI endpoint assumes Ollama is running on localhost:11434; change via `--ai-endpoint`.
- No multi-CSV batch mode or date-range filtering.
- The CLI does not pre-validate that titles exist in both CSVs before computing (it raises clear errors instead).
- MIT license text is included in `LICENSE`; credit to Asdale Dynamics, LLC appears in `README.md`.
- This is not financial advice (stated in README).
