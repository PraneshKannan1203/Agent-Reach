# ClickPost Market Research Agent

A local research MVP for collecting dated public evidence, saving research runs, and producing citation-linked reports. This repository is a market research application; it is **not** the separate Agent Reach CLI project. The Agent Reach collector is an optional future integration.

## Requirements and why

- **Python 3.10 or newer** — runs the FastAPI application and its dependencies.
- **Internet access** — required to retrieve public Wikipedia pages. The collector uses Wikipedia's public API and does not need an API key.
- **No LLM key or paid account is required for the implemented workflow** — reports contain source excerpts and provenance rather than generated conclusions.
- **Optional later:** a permitted web-search/source provider and its API credentials for broader coverage; an LLM provider key only if evidence-grounded analysis is added; PostgreSQL, authentication, and a deployment host for a shared production service.

Keep any future secrets in local environment variables or an ignored `.env` file. Never commit real credentials.

## Run on Windows PowerShell

```powershell
gh repo clone PraneshKannan1203/Agent-Reach
Set-Location Agent-Reach
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m uvicorn market_research_agent.main:app --reload
```

If GitHub CLI (`gh`) is unavailable, use:

```powershell
git clone https://github.com/PraneshKannan1203/Agent-Reach.git
Set-Location Agent-Reach
```

Open <http://127.0.0.1:8000>. The API and interactive schema are at <http://127.0.0.1:8000/docs>. Stop the development server with `Ctrl+C`.

On macOS/Linux, activate the environment with `source .venv/bin/activate`.

## What works

- Create a research run for a company and optional competitors.
- Search up to eight requested companies against Wikipedia's public API.
- Save source URLs, excerpts, retrieval time, source last-edit time, and content hashes in local SQLite.
- Create an evidence report with source IDs and disclose failures and evidence gaps.
- Reopen previous runs and reports in the UI or API.

The API is also available directly:

- `POST /api/v1/research-runs` — collect evidence and create a report.
- `GET /api/v1/research-runs` — list saved runs.
- `GET /api/v1/research-runs/{run_id}` — retrieve the brief, evidence, source status, and report.
- `GET /api/v1/health` — health check.

## Important limitations

This is a **single-source evidence-gathering MVP**, not a comprehensive or production-ready market analyst. Wikipedia may have no page for a company and is not sufficient by itself to substantiate market strategy. The report preserves excerpts and cites them but intentionally does not invent prices, customer outcomes, SWOT conclusions, or recommendations. A source's last-edit timestamp is not presented as its original publication date.

The following remain future work: additional permitted web/search and Agent Reach adapters, corroboration from company and industry sources, evidence-backed claim extraction and model analysis, date-range filtering, historical-run comparison, Markdown/PDF export, authentication, background jobs, and multi-user deployment. See [requirements](docs/requirements.md), [architecture](docs/architecture.md), and [build roadmap](docs/roadmap.md).

## Tests

```powershell
python -m pytest -q
```
