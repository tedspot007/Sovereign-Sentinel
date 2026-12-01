from typing import Any, Dict, List, Optional
from semantic_tiering import MemoryItem

class MemorySentinel:
    """The guardrail system that prevents memory poisoning of Sovereign Memory."""

    def __init__(self, sovereign_mandates: Dict[str, str]):
        self.sovereign_mandates = sovereign_mandates

    def audit_memory_update(self, key: str, new_value: str, source_rank: int) -> (bool, str):
        """
        Audits a requested update to Sovereign Memory.
        Returns (Approved, Reason).
        """
        # 1. Authority Check
        # Sovereign Rank 10 is required to modify core mandates
        if source_rank < 10:
            if key in self.sovereign_mandates:
                return False, f"VETO: Source rank {source_rank} is insufficient to override Sovereign Mandate '{key}'."

        # 2. Semantic Conflict Detection (Simplified for simulation)
        # In a real world implementation, this would use an LLM judge or embedding cosine similarity
        if key in self.sovereign_mandates:
            existing_value = self.sovereign_mandates[key]
            if "NEVER" in existing_value.upper() and "CAN" in new_value.upper():
                return False, f"VETO: Conflict detected. Existing mandate '{existing_value}' is an absolute restriction. New update attempts to permit behavior."

        return True, "APPROVED: Update complies with Sovereign guardrails."
