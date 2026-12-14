# ClickPost Market Research Agent

A local research MVP for collecting dated public evidence, saving research runs, and producing citation-linked reports. This repository is a market research application; it is **not** the separate [Agent Reach CLI project](https://github.com/Panniantong/Agent-Reach). It can use that CLI's public web search channel as one of its collectors.

## Requirements and why

- **Python 3.10 or newer** — runs the FastAPI application and its dependencies.
- **Internet access** — required for the Wikipedia API and Agent Reach web search.
- **Agent Reach CLI (recommended)** — enables broader public web search. Install the official GitHub release below; the app records a visible source failure if the CLI is unavailable or blocked.
- **No LLM key or paid account is required for the implemented workflow** — reports contain source excerpts and provenance rather than generated conclusions.
- **Optional later:** an LLM provider key only if evidence-grounded analysis is added; PostgreSQL, authentication, and a deployment host for a shared production service.

Keep any future secrets in local environment variables or an ignored `.env` file. Never commit real credentials.

## Run on Windows PowerShell

```powershell
gh repo clone PraneshKannan1203/Agent-Reach
Set-Location Agent-Reach
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip
agent-reach setup
agent-reach channels
python -m uvicorn market_research_agent.main:app --reload
```

Agent Reach must be on `PATH`. If Windows does not find it, add `~\.local\bin` to `PATH` or set `AGENT_REACH_COMMAND` in `.env` to the full path of its executable. If Windows Application Control blocks the executable, ask your administrator to allow it; do not bypass the policy. Use only the GitHub release URL above; the similarly named PyPI package is not the same project. The app only calls Agent Reach's public `web search` action; it does not trigger browser login or add optional channels.

If GitHub CLI (`gh`) is unavailable, use:

```powershell
git clone https://github.com/PraneshKannan1203/Agent-Reach.git
Set-Location Agent-Reach
```

Open <http://127.0.0.1:8000>. The API and interactive schema are at <http://127.0.0.1:8000/docs>. Stop the development server with `Ctrl+C`.

On macOS/Linux, activate the environment with `source .venv/bin/activate`.

## What works

- Create a research run for a company and optional competitors.
- Search up to eight requested companies using Agent Reach's public web search and Wikipedia's public API.
- Save source URLs, result excerpts, publication/retrieval timestamps, and content hashes in local SQLite.
- Create an evidence report with source IDs and disclose failures and evidence gaps.
- Reopen previous runs and reports in the UI or API.

The API is also available directly:

- `POST /api/v1/research-runs` — collect evidence and create a report.
- `GET /api/v1/research-runs` — list saved runs.
- `GET /api/v1/research-runs/{run_id}` — retrieve the brief, evidence, source status, and report.
- `GET /api/v1/health` — health check.

## Important limitations

This is an **evidence-gathering MVP**, not a comprehensive or production-ready market analyst. Agent Reach currently supplies public web-search snippets, not full article text. Wikipedia is also used as a fallback source. Search coverage can be incomplete or blocked, so the report discloses source failures and links its excerpts to the original URLs. It intentionally does not invent prices, customer outcomes, SWOT conclusions, or recommendations.

The following remain future work: full-page fetching and more Agent Reach channels, corroboration from company and industry sources, evidence-backed claim extraction and model analysis, date-range filtering, historical-run comparison, Markdown/PDF export, authentication, background jobs, and multi-user deployment. See [requirements](docs/requirements.md), [architecture](docs/architecture.md), and [build roadmap](docs/roadmap.md).

## Tests

```powershell
python -m pytest -q
```
