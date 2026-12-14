from collections import defaultdict

from market_research_agent.schemas import ResearchBriefCreate, SourceDocument, SourceStatus


def build_report(
    brief: ResearchBriefCreate,
    documents: list[SourceDocument],
    source_status: SourceStatus,
) -> str:
    """Build a citation-linked evidence report without synthesizing unsupported claims."""
    by_subject: dict[str, list[tuple[int, SourceDocument]]] = defaultdict(list)
    ordered_documents = sorted(
        documents, key=lambda document: (document.subject, document.title or "", document.url or "")
    )
    for index, document in enumerate(ordered_documents, start=1):
        by_subject[document.subject].append((index, document))

    lines = [
        f"# Public-source research: {brief.company}",
        "",
        f"- Geography requested: {brief.geography}",
        f"- Time period requested: {brief.time_period or 'Not specified'}",
        f"- Retrieved evidence pages: {len(documents)}",
        "- Source used: English Wikipedia public API",
        "",
        "## Research questions",
        "",
        *([f"- {question}" for question in brief.research_questions]
          or ["No specific research questions were supplied."]),
        "",
        "## Executive summary",
        "",
        "This report contains source excerpts and provenance only. It does not claim that "
        "Wikipedia coverage is complete or independently verified, and it does not generate "
        "market conclusions from limited evidence.",
        "",
        "## Company and product profile",
        "",
    ]
    for subject in [brief.company, *brief.competitors]:
        lines.extend(_subject_lines(subject, by_subject.get(subject, [])))

    lines.extend(["## Competitor comparison", ""])
    if brief.competitors:
        lines.append("Coverage by requested company:")
        for subject in [brief.company, *brief.competitors]:
            count = len(by_subject.get(subject, []))
            lines.append(f"- {subject}: {count} source page(s) retrieved.")
        lines.append(
            "This is a source-coverage comparison, not a validated comparison of products, "
            "pricing, customers, integrations, or positioning."
        )
    else:
        lines.append("No competitors were specified in this research brief.")

    for heading in (
        "Industry trends", "Customer needs and pain points", "SWOT analysis",
        "Strategic opportunities and next steps",
    ):
        lines.extend([
            "",
            f"## {heading}",
            "",
            "Not assessed in this MVP. These conclusions require broader, corroborated sources "
            "and explicit analysis; no finding is inferred from missing evidence.",
        ])

    lines.extend(["", "## Evidence gaps and collection limitations", ""])
    if source_status.error_message:
        lines.append(f"- Collection status: {source_status.status}. {source_status.error_message}")
    if not documents:
        lines.append("- No evidence pages were returned for this run.")
    lines.extend([
        "- This MVP uses one public encyclopedia source and may return no page for a company.",
        "- The source's last-edit timestamp is shown where available; it is not represented as "
        "the original publication date.",
        "- Geography and time period are captured as requested scope but are not filters in this "
        "single-source MVP.",
        "- No paywalled, login-restricted, or private source was accessed.",
        "",
        "## Sources and evidence excerpts",
        "",
    ])
    if not documents:
        lines.append("No source records are available.")
    for index, document in enumerate(ordered_documents, start=1):
        updated = document.source_updated_at.isoformat() if document.source_updated_at else "Unknown"
        lines.extend([
            f"### [E{index}] {document.title or 'Untitled page'}",
            "",
            f"- Subject searched: {document.subject}",
            f"- Publisher: {document.publisher or document.source_name}",
            f"- URL: {document.url or 'Unavailable'}",
            f"- Source last updated: {updated}",
            f"- Retrieved: {document.retrieved_at.isoformat()}",
            "",
            f"> {document.excerpt}",
            "",
        ])
    return "\n".join(lines).rstrip() + "\n"


def _subject_lines(subject: str, evidence: list[tuple[int, SourceDocument]]) -> list[str]:
    lines = [f"### {subject}", ""]
    if not evidence:
        lines.append("No matching page was retrieved from the configured public source.")
    else:
        for index, document in evidence:
            lines.append(
                f'- [E{index}] {document.title or "Untitled page"}: "{document.excerpt}"'
            )
    lines.append("")
    return lines
