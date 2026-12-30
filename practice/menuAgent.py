
from smolagents import CodeAgent, tool, LiteLLMModel


@tool
def suggest_menu(occasion: str) -> str:
    """
    Suggest a menu based on the occasion.

    Args:
        occasion: casual, formal, superhero, or custom.
    """
    if occasion == "casual":
        return "Pizza, snacks, and drinks."
    elif occasion == "formal":
        return "3-course dinner with wine and dessert."
    elif occasion == "superhero":
        return "Buffet with high-energy and healthy food."
    else:
        return "Boss Azhar will make the menu himself for this occasion."


# Connect to your locally running Ollama model
model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:1.5b",
    api_base="http://localhost:11434",
    num_ctx=4096
)
agent = CodeAgent(
    tools=[suggest_menu],
    model=model
)
print("Available tools:", agent.tools.keys())
agent.run(
    "You MUST call suggest_menu with occasion='cheezy'. "
    "Do not use web_search or invent a menu yourself. "
    "Return the exact result from the tool."
)