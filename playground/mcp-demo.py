from smolagents import MCPClient, CodeAgent, ToolCallingAgent
from smolagents import LiteLLMModel

model = LiteLLMModel(
    model_id="litellm_proxy/cody::claude-sonnet-4",
    api_base="http://localhost:4000",
    api_key="noop"
)
with MCPClient({"url": "https://server.smithery.ai/@mochow13/google-scholar-mcp/mcp?api_key=71d04fb3-200a-4a5a-a588-15cc66869902&profile=familiar-crane-Wqf4g6", "transport": "streamable-http"}) as tools:
    agent = ToolCallingAgent(tools=tools, model=model)
    agent.run("What is the research interest area of AI Humayun from Google?")
