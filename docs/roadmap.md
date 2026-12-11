# Build roadmap

## Phase 0 — Define a first question

- Pick 3–5 competitors and an initial geography.
- Decide the time window and report audience.
- Write a short list of questions the report must answer.

## Phase 1 — Make the scaffold yours

- Review product requirements and edit report fields.
- Run the local UI and API.
- Add sample source records (clearly labelled as sample) to validate display and report layout.

## Phase 2 — Collect real evidence

- Implement a web search/page reader adapter.
- Add Agent Reach for selected channels where it helps.
- Store URL, title, publisher, published/retrieved dates, excerpt, and collection errors.
- Add duplicate detection and source limits.

## Phase 3 — Analyze and cite

- Configure an LLM provider using environment variables.
- Extract structured claims before drafting prose.
- Require evidence IDs for report claims and validate citation coverage.
- Add competitor matrix, trend/pain-point themes, SWOT, and recommendation sections.

## Phase 4 — History and usability

- Compare reports across dated runs.
- Add Markdown export and source filters.
- Add user edits/feedback for incorrect claims and source quality.

## Phase 5 — Production readiness

- PostgreSQL, background jobs, authentication, permissions, observability, deployment, backups, and policy review.

Do not begin with a large multi-agent framework. Get one traceable research run working end to end first.
