from typing import Dict, Any
from memory import Memory
from tools import Tool

class Agent:
    def __init__(self, name: str, role: str, memory: Memory, tools: Dict[str, Tool]):
        self.name = name
        self.role = role
        self.memory = memory
        self.tools = tools

    def think(self, user_input: str) -> str:
        """Decide which action to take based on simple rules."""
        text = (user_input or "").lower()
        if text.startswith("search "):
            return "search"
        if text.startswith("summary "):
            return "summary"
        if text.startswith("clear memory"):
            return "clear_memory"
        # default: store
        return "store"

    def act(self, action: str, user_input: str) -> Any:
        """Perform action using tools or memory."""
        if action == "search":
            tool = self.tools.get("search")
            query = user_input[len("search "):].strip()
            return tool.use(query) if tool else "Search tool not available."

        if action == "summary":
            tool = self.tools.get("summary")
            text = user_input[len("summary "):].strip()
            return tool.use(text) if tool else "Summary tool not available."

        if action == "clear_memory":
            self.memory.clear()
            return "Memory cleared."

        # store everything else
        self.memory.store(user_input)
        return "Stored in memory."

    def run(self, user_input: str) -> Any:
        action = self.think(user_input)
        result = self.act(action, user_input)
        return result

    def __repr__(self):
        return f"<Agent {self.name} role={self.role}>"
