import json
import os
from typing import Any, Dict, Optional
from datetime import datetime

class PersistenceLayer:
    """Handles the physical storage of Sovereign and Working memory."""

    def __init__(self, storage_dir: str = "memory_store"):
        self.storage_dir = storage_dir
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)

        self.sovereign_path = os.path.join(self.storage_dir, "sovereign_memory.json")
        self.working_path = os.path.join(self.storage_dir, "working_memory.json")

    def save_sovereign(self, data: Dict[str, Any]):
        """Atomic write to sovereign memory."""
        temp_path = self.sovereign_path + ".tmp"
        with open(temp_path, 'w') as f:
            json.dump(data, f, indent=4)
        os.replace(temp_path, self.sovereign_path)

    def load_sovereign(self) -> Dict[str, Any]:
        if not os.path.exists(self.sovereign_path):
            return {}
        with open(self.sovereign_path, 'r') as f:
            return json.load(f)

    def save_working(self, data: Dict[str, Any]):
        with open(self.working_path, 'w') as f:
            json.dump(data, f, indent=4)

    def load_working(self) -> Dict[str, Any]:
        if not os.path.exists(self.working_path):
            return {}
        with open(self.working_path, 'r') as f:
            return json.load(f)
