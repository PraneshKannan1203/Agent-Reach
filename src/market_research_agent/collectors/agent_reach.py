"""Agent Reach adapter placeholder.

Implement after checking the installed CLI's channels/actions and output formats.
Do not assume optional/login-based channels are configured.
"""
from market_research_agent.config import settings
from market_research_agent.schemas import ResearchBriefCreate, SourceDocument


class AgentReachCollector:
    name = "agent_reach"

    def available(self) -> bool:
        # TODO: use shutil.which(settings.agent_reach_command), then probe channels.
        return settings.agent_reach_enabled

    def collect(self, brief: ResearchBriefCreate) -> list[SourceDocument]:
        if not self.available():
            return []
        raise NotImplementedError("Implement CLI invocation, timeout handling, and output parsing here.")
