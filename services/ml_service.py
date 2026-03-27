from typing import Optional
from functools import lru_cache
from agents.orchestrator import OrchestratorAgent

class MLService:
    _instance = None
    _orchestrator: Optional[OrchestratorAgent] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MLService, cls).__new__(cls)
        return cls._instance

    @lru_cache(maxsize=1)
    def get_orchestrator(self) -> OrchestratorAgent:
        if self._orchestrator is None:
            self._orchestrator = OrchestratorAgent()
        return self._orchestrator

ml_service = MLService()

