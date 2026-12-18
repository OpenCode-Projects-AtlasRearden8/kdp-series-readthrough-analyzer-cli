Problem: An indie author who launched a 4-book fantasy series on KDP cannot reliably answer "How many readers who purchased Book 1 also bought Book 2?" because KDP’s web dashboard only shows aggregate sales per title, and the only CSV export bundles all books together without per-book readthrough metrics. The author currently copies numbers into a Google Sheet, spends 2–3 hours per month reformatting, and still misses the drop-off point between Book 2 and Book 3.

Who: Independent fiction authors running serialized series on KDP who use Kindle Unlimited and need to track per-book readthrough and borrow revenue to inform promo budgets and future writing investments.

Today: They manually download two CSVs from KDP (Sales and KENP), stitch them in a spreadsheet, rely on broken VLOOKUP formulas, and squint at bar charts. When formulas break (e.g., KDP adds a new column), the sheet produces silent errors. They often over-spend on newsletter promos because they can’t see that readthrough drops 40% between Book 2 and Book 3, or under-invest because they misattribute low Book 3 sales to marketing rather than content fatigue.

Alternatives: 1) KDP’s native Sales Dashboard — offers per-title totals but no readthrough funnel, no CSV export with per-book KENP trends, and no drop-off alerts. 2) Generic author spreadsheets / templates found on KDP forums — require manual formula maintenance, break when KDP changes column order, lack automated drop-off flagging, and export only to static tables, not Markdown/JSON.

Why this wins: Automated import of both Sales and KENP CSVs with column-normalization, computed book-to-book readthrough percentages, automatic drop-off point flagging when readthrough falls below a configurable threshold, and Markdown/JSON export for further analysis or sharing. Optional OpenAI-compatible endpoint (default Ollama) drafts plain-English insights from the data without leaving the terminal, turning raw numbers into actionable commentary.

VERDICT: BUILD