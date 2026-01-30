from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.agent_tool import AgentTool

# --------------------------
# Sub-agents
# --------------------------

researcher = LlmAgent(
    name="researcher",
    instruction="Find deep and accurate facts.",
    model="gemini-2.5-flash"
)

writer = LlmAgent(
    name="writer",
    instruction="Explain things in simple language.",
    model="gemini-2.5-flash"
)

# --------------------------
# Tools (correct)
# --------------------------

research_tool = AgentTool(researcher)
write_tool = AgentTool(writer)

# --------------------------
# Root agent
# --------------------------

root_agent = LlmAgent(
    name="root_agent",
    model="gemini-flash-latest",
    instruction="""
    1. When a user provides a topic, use the research tool first.
    2. Then use the write_simple tool to simplify the explanation.
    """,
    tools=[research_tool, write_tool]
)
