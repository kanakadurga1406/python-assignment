# memory.py
from typing import Any, List

class Memory:
    """Simple memory: stores items in a list."""
    def __init__(self):
        self._data: List[Any] = []

    def store(self, item: Any) -> None:
        """Store an item in memory."""
        self._data.append(item)

    def retrieve(self) -> List[Any]:
        """Return all stored items."""
        return list(self._data)

    def clear(self) -> None:
        """Clear memory."""
        self._data.clear()

    def __repr__(self):
        return f"<Memory items={len(self._data)}>"
