"""Web search/page reader adapter placeholder."""
from market_research_agent.schemas import ResearchBriefCreate, SourceDocument


class WebCollector:
    name = "web"

    def collect(self, brief: ResearchBriefCreate) -> list[SourceDocument]:
        # TODO: connect a permitted search provider or Agent Reach web channel.
        return []
