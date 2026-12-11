# Architecture

## Design

Keep collection, evidence, analysis, reporting, and UI separate. Agent Reach is an optional collection adapter. It does not provide the report workflow, company-specific research plan, evidence database, or dashboard.

```text
Browser UI
   | HTTP / JSON
FastAPI routes
   | validate and coordinate
Research service
   +-- source adapters (web / Agent Reach / Apify / uploads)
   +-- normalization and deduplication
   +-- evidence and claim extraction
   +-- analysis and report generation
   +-- history comparison
   |
Repository layer --> SQLite for local MVP --> PostgreSQL when deployed
```

## Main records

- **ResearchRun**: target company, competitors, geography, period, questions, status, created/finished timestamps.
- **SourceDocument**: source, URL, title, dates, retrieved content/excerpt, content hash, collection status.
- **EvidenceClaim**: normalized statement/theme, category, confidence, evidence links, fact/inference label.
- **Report**: structured sections and claim references, associated with a run.
- **SourceStatus**: adapter name, channel, run status, result count, error message.

## Research workflow

1. Validate the brief and expand it into search questions.
2. Run enabled collectors with timeouts and per-source limits.
3. Normalize, deduplicate, and store documents with provenance.
4. Extract claims and themes with evidence references.
5. Analyze competitors, trends, customer pain points, SWOT, and opportunities.
6. Check citation coverage and flag unsupported assertions.
7. Save the report and compare with the previous run.

## Local MVP choices

- Python + FastAPI for the API.
- Plain HTML/JavaScript static UI to keep setup small.
- SQLite for local run history.
- Pydantic schemas for input/output contracts.
- Provider interfaces so the LLM and data collectors can be swapped.

## Production upgrades

Add PostgreSQL, object storage for large source snapshots, a background job queue, authentication and role-based access, rate limits, audit logs, monitoring, and scheduled runs when the single-user MVP is valuable. Add vector search only if keyword/database retrieval is insufficient.

## Agent Reach boundary

Wrap Agent Reach behind a collector interface. Probe installed channels, invoke only supported actions, capture raw output and URLs, parse into the common document format, and record failures. Do not assume every channel is installed or accessible; login-restricted or experimental channels need explicit status and fallbacks.
