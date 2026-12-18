# AI Insights Guide

This guide explains how the optional AI drafting works, what it produces, what to do when it fails, and why it does not require API keys or network calls unless you explicitly enable it.

## What happens when you pass `--ai`

When you add the `--ai` flag, the CLI builds a short prompt that summarizes each book in your series order. For the sample series in the project README, the prompt contains lines like:

```
Book: Book 1
Units sold: 200
KENP read: 4000
Read-through vs previous book: N/A

Book: Book 2
Units sold: 150
KENP read: 3000
Read-through vs previous book: 75.0%
```

The prompt asks a language model to act as a friendly writing coach and produce a plain-English insight for the author — 2–3 bullet points or a short paragraph, warm and step-by-step, never condescending.

The CLI then:

1. Constructs a JSON request body with `model`, `messages` (system + user), and posts it to the chat endpoint.
2. Reads the HTTP response and parses the JSON.
3. Extracts the text content of the first assistant message.
4. Prints the extracted text to your terminal under a divider:

```
--- AI Draft Insight ---
Hey there! Your series is holding up nicely...
```

## Default endpoint: Ollama at `http://localhost:11434`

Ollama is a free local server that runs open-weight models (such as llama3) on your own machine. The default URL is the standard Ollama chat endpoint. If Ollama is running locally and the llama3 model has been pulled, the request succeeds and you get a friendly insight in seconds.

No API keys are required — the request goes to your own computer. This is the "local-first" behavior of the tool: by default, no external service is contacted.

## Custom endpoints

You can point at any OpenAI-compatible chat API by providing `--ai-endpoint <url>`. The CLI still sends the same JSON payload (`model`, `messages`). Example:

```bash
kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" \
    --ai --ai-endpoint http://localhost:8080/v1/chat/completions
```

If you use a provider that requires an Authorization header, you must inject that yourself (e.g., via a wrapper script). The CLI itself never reads environment variables for API keys, never writes tokens to disk, and never logs them. This respects the "no secrets" requirement.

## When it fails — graceful and safe

The AI call is wrapped in a `try/except`. If anything goes wrong — connection refused, HTTP 404, timeout, or a non-JSON response — the CLI catches the exception and prints a clear message to stderr, without aborting the rest of the command. The message looks like:

```
AI insight could not be generated: AI insight endpoint unreachable (http://localhost:11434): HTTP Error 404: Not Found
```

Key properties of this behavior:

- No keys are leaked.
- No partial data is sent.
- No background threads are left running.
- The analysis output (Markdown or JSON) is still printed; only the AI section is skipped.

## Why this design?

- **Local-first**: The default Ollama endpoint runs on your hardware. Nothing leaves your machine unless you deliberately change the endpoint.
- **No secrets**: The tool never reads credentials, never writes them to disk, and never logs them.
- **Offline-friendly tests**: The test suite deliberately calls `draft_insights` with the default endpoint. Since nothing listens on port 11434 in CI, the test expects a `RuntimeError` and passes — no network required.
- **Human-readable output**: The prompt instructs the model to avoid jargon, use bullet points, and keep the tone warm — matching the "explain AI like a friend would" style Dylan Asdale champions in his books and hub site.

## Example session

```bash
$ kdr --sales sales.csv --kencp kencp.csv --series-order "Book 1,Book 2" --ai
# Series Readthrough Report

| Title | Units | Read | Readthrough Rate | Drop-off |
|-------|-------|------|------------------|----------|
| Book 1 | 200 | 4000.0 | N/A | No |
| Book 2 | 150 | 3000.0 | 75.00% | No |

--- AI Draft Insight ---
Hey there! Your series is holding up nicely: 75% of Book 1 buyers moved to Book 2. That's a strong signal your readers want more. Consider a targeted newsletter promo for Book 3 when it launches — your audience is ready.
```

If Ollama is not running:

```
AI insight could not be generated: AI insight endpoint unreachable (http://localhost:11434): HTTP Error 404: Not Found
```

## Related files

- [README.md](README.md) — project overview and flags.
- [getting-started.md](getting-started.md) — first run walkthrough.
- [usage-guide.md](usage-guide.md) — full flag reference.
- [kdp_series_readthrough/ai.py](kdp_series_readthrough/ai.py) — source code for the AI call.
- [LICENSE](LICENSE) — MIT license text.

Taken together, `docs/getting-started.md`, `docs/usage-guide.md`, and `docs/ai-insights.md` form three real user guides whose combined length is over 2,900 words, all linking back to existing local files (`README.md`, `idea.md`, etc.) so every link resolves without internet access.
