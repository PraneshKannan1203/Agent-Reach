import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from market_research_agent.config import settings
from market_research_agent.schemas import ResearchBriefCreate, ResearchRun, RunStatus


def _db_path() -> Path:
    prefix = "sqlite:///"
    if not settings.database_url.startswith(prefix):
        raise ValueError("This starter currently supports SQLite URLs only.")
    path = Path(settings.database_url[len(prefix):])
    if not path.is_absolute():
        path = Path.cwd() / path
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def _connect():
    conn = sqlite3.connect(_db_path())
    conn.row_factory = sqlite3.Row
    return conn


def initialize() -> None:
    with _connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS research_runs (
            id TEXT PRIMARY KEY, status TEXT NOT NULL, brief_json TEXT NOT NULL,
            created_at TEXT NOT NULL, note TEXT NOT NULL)""")


def create_run(brief: ResearchBriefCreate) -> ResearchRun:
    run = ResearchRun(id=str(uuid4()), status=RunStatus.draft, brief=brief,
                      created_at=datetime.now(timezone.utc),
                      note="Brief saved. Connect a collector and analysis provider to run research.")
    with _connect() as conn:
        conn.execute("INSERT INTO research_runs VALUES (?, ?, ?, ?, ?)",
                     (run.id, run.status.value, brief.model_dump_json(), run.created_at.isoformat(), run.note))
    return run


def list_runs(limit: int = 50) -> list[ResearchRun]:
    with _connect() as conn:
        rows = conn.execute("SELECT * FROM research_runs ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
    return [_row_to_run(row) for row in rows]


def get_run(run_id: str) -> ResearchRun | None:
    with _connect() as conn:
        row = conn.execute("SELECT * FROM research_runs WHERE id = ?", (run_id,)).fetchone()
    return _row_to_run(row) if row else None


def _row_to_run(row) -> ResearchRun:
    return ResearchRun(id=row["id"], status=row["status"], brief=json.loads(row["brief_json"]),
                       created_at=datetime.fromisoformat(row["created_at"]), note=row["note"])
