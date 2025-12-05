# main.py
from memory import Memory
from tools import SearchTool, SummaryTool
from agent import Agent

def main():
    memory = Memory()
    tools = {
        "search": SearchTool(),
        "summary": SummaryTool(max_len=120)
    }
    agent = Agent("Agent", "helper", memory, tools)

    print("Agent ready. Commands:")
    print(" - search <query>")
    print(" - summary <text>")
    print(" - clear memory")
    print(" - show memory")
    print(" - exit")

    while True:
        user_input = input("\n> ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Goodbye.")
            break
        if user_input.lower() == "show memory":
            print("Memory contents:", memory.retrieve())
            continue

        output = agent.run(user_input)
        print("->", output)

if __name__ == "__main__":
    main()
