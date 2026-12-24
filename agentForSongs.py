
from smolagents import CodeAgent, DuckDuckGoSearchTool, InferenceClientModel

model = InferenceClientModel(
    model_id="meta-llama/Llama-3.3-70B-Instruct"
)

agent = CodeAgent(
    tools=[DuckDuckGoSearchTool()],
    model=model
)

agent.run("Search for the best music recommendations for a party at Wayne's mansion.")
