from market_research_agent.schemas import ResearchBriefCreate, ResearchRun
from market_research_agent.storage import create_run


def save_research_brief(brief: ResearchBriefCreate) -> ResearchRun:
    """Persist an initial research brief. Collection/analysis are future phases."""
    return create_run(brief)
