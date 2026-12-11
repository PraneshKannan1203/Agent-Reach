from typing import Protocol
from market_research_agent.schemas import ResearchBriefCreate, SourceDocument


class Collector(Protocol):
    name: str

    def collect(self, brief: ResearchBriefCreate) -> list[SourceDocument]:
        """Return normalized source documents with provenance."""
        ...
