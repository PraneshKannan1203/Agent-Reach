# ClickPost Market Research Agent

A fresh, Git-ready starter for a research assistant focused on ClickPost and its market. It includes a small FastAPI service, a browser UI, a SQLite research-run history, requirements and architecture notes, and replaceable collector/analysis modules.

**This is a scaffold, not a finished researcher.** It saves research briefs and shows them in the UI, but it does not yet collect live sources or generate factual competitor analysis. Those functions are deliberately marked as extension points so you can add providers and credentials later.

## Quick start

Requirements: Python 3.10 or newer.

```powershell
cd clickpost_market_research_agent
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m uvicorn market_research_agent.main:app --reload
```

Open http://127.0.0.1:8000. API documentation is at http://127.0.0.1:8000/docs.

On macOS/Linux, activate with `source .venv/bin/activate`.

## What works now

- Create a research brief for ClickPost or another company.
- Save and revisit briefs in local SQLite history.
- Browse a small UI and inspect API routes.
- Configure a list of competitor names and research scope.

## What you add later

- Source adapters: web search, Agent Reach, Apify, review platforms, and internal files.
- Extraction and evidence normalization.
- LLM-backed analysis and citation checks.
- User authentication, multi-user database, exports, scheduled monitoring, and deployment.

See [requirements](docs/requirements.md), [architecture](docs/architecture.md), and [build roadmap](docs/roadmap.md). Never commit real API keys; use `.env` locally and keep it ignored by Git.
