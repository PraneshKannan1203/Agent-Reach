from datetime import datetime, timezone

from market_research_agent.schemas import ResearchBriefCreate, ResearchRun
from market_research_agent.collectors.base import CollectionResult
from market_research_agent.collectors.web import WebCollector
from market_research_agent.schemas import RunStatus, SourceStatus
from market_research_agent.services.reporting import build_report
from market_research_agent.storage import create_run, get_run, save_research_results


def save_research_brief(brief: ResearchBriefCreate) -> ResearchRun:
    """Save a brief, collect public evidence, and persist a cited evidence report."""
    run = create_run(brief)
    result: CollectionResult = WebCollector().collect(brief)
    errors = list(result.errors)
    if not result.documents and not errors:
        errors.append("The public source returned no matching pages.")
    source_status_value = (
        "failed" if errors and not result.documents else
        "partial" if errors else "completed"
    )
    status = (
        RunStatus.failed if not result.documents else
        RunStatus.partial if errors else
        RunStatus.completed
    )
    note = (
        f"Collected {len(result.documents)} evidence page(s)."
        if status == RunStatus.completed else
        f"Collected {len(result.documents)} evidence page(s) with limitations."
    )
    source_status = SourceStatus(
        source_name="wikipedia",
        status=source_status_value,
        result_count=len(result.documents),
        error_message=" ".join(errors) or None,
        updated_at=datetime.now(timezone.utc),
    )
    report = build_report(brief, result.documents, source_status)
    save_research_results(run.id, status, note, result.documents, source_status, report)
    saved_run = get_run(run.id)
    if saved_run is None:
        raise RuntimeError(f"Research run {run.id} disappeared after saving.")
    return saved_run
