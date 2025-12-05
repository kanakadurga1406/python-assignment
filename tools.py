from typing import Any

class Tool:
    """Base tool class. Child classes implement use()."""
    def use(self, input_data: Any) -> Any:
        raise NotImplementedError("Tool.use must be implemented by subclasses")

class SearchTool(Tool):
    """Fake search tool - returns simulated search results.
       Replace implementation with real HTTP calls if desired.
    """
    def use(self, query: str) -> str:
        # Simple fake search result
        return f"Simulated search results for: '{query}'"

class SummaryTool(Tool):
    """Simple summarizer: returns the first N chars + ellipsis."""
    def __init__(self, max_len: int = 100):
        self.max_len = max_len

    def use(self, text: str) -> str:
        if not text:
            return "No text provided for summary."
        if len(text) <= self.max_len:
            return text
        return text[: self.max_len].rstrip() + "..."
