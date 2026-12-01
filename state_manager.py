from typing import Any, Dict, Optional
from persistence_layer import PersistenceLayer
from memory_sentinel import MemorySentinel
from semantic_tiering import SemanticTiering, MemoryItem
from datetime import datetime

class StateManager:
    """The core engine for moving data between Hot, Warm, and Cold storage."""

    def __init__(self):
        self.persistence = PersistenceLayer()
        self.sovereign_memory = self.persistence.load_sovereign()
        self.working_memory = self.persistence.load_working()
        self.sentinel = MemorySentinel(self.sovereign_memory)

        # Hot memory is effectively the current runtime state
        self.hot_memory: Dict[str, MemoryItem] = {}

    def add_to_hot(self, key: str, content: str, importance: float = 1.0):
        """Adds information to the ephemeral prompt layer."""
        self.hot_memory[key] = MemoryItem(content=content, importance=importance)
        print(f"[Hot] Added: {key}")

    def process_hot_memory(self):
        """Analyzes hot memory and promotes items to working memory based on tiering logic."""
        to_promote = []
        for key, item in self.hot_memory.items():
            item.access_count += 1 # Simulate usage
            promotion = SemanticTiering.should_promote(item)
            if promotion == "working":
                to_promote.append(key)

        for key in to_promote:
            self.promote_to_working(key)

    def promote_to_working(self, key: str):
        item = self.hot_memory.pop(key)
        self.working_memory[key] = item.content
        self.persistence.save_working(self.working_memory)
        print(f"[Warm] Promoted {key} to Working Memory")

    def request_sovereign_update(self, key: str, content: str, source_rank: int):
        """Attempts to move a piece of information into Sovereign (Cold) memory."""
        approved, reason = self.sentinel.audit_memory_update(key, content, source_rank)

        if approved:
            self.sovereign_memory[key] = content
            self.persistence.save_sovereign(self.sovereign_memory)
            print(f"[Cold] APPROVED: {key} committed to Sovereign Memory.")
        else:
            print(f"[Cold] REJECTED: {reason}")

    def get_memory(self, key: str) -> Optional[str]:
        """Retrieves memory searching from Hot -> Warm -> Cold."""
        if key in self.hot_memory:
            return self.hot_memory[key].content
        if key in self.working_memory:
            return self.working_memory[key]
        if key in self.sovereign_memory:
            return self.sovereign_memory[key]
        return None
