from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime, timedelta

@dataclass
class MemoryItem:
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    tier: str = "ephemeral"  # ephemeral, working, sovereign
    importance: float = 1.0
    access_count: int = 0
    metadata: Dict[str, Any] = field(default_factory=dict)

class SemanticTiering:
    """Logic to determine the 'half-life' and promotion path of information."""

    PROMOTION_THRESHOLD = 5  # Accesses required to move Ephemeral -> Working
    SOVEREIGN_THRESHOLD = 10  # Accesses/Importance to move Working -> Sovereign

    @staticmethod
    def calculate_half_life(item: MemoryItem) -> datetime:
        """Determines when a piece of information should be purged or demoted."""
        if item.tier == "ephemeral":
            return item.timestamp + timedelta(hours=1)
        elif item.tier == "working":
            return item.timestamp + timedelta(days=1)
        return datetime.max  # Sovereign memory is permanent

    @staticmethod
    def should_promote(item: MemoryItem) -> Optional[str]:
        """Determines the next tier for a piece of information."""
        if item.tier == "ephemeral" and item.access_count >= SemanticTiering.PROMOTION_THRESHOLD:
            return "working"
        if item.tier == "working" and (item.access_count >= SemanticTiering.SOVEREIGN_THRESHOLD or item.importance >= 5.0):
            return "sovereign"
        return None
