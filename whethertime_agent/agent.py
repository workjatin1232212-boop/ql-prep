from google.adk.agents.llm_agent import LlmAgent, Agent
from google.adk.tools.agent_tool import AgentTool

# Example LLM agent as a tool
time_agent = LlmAgent(
    name="time_agent",
    model="gemini-flash-latest",
    instruction="Return the time and weather for the given city"
)

time_tool = AgentTool(agent=time_agent)  # <-- wrap an Agent, not a function

root_agent = Agent(
    name="root_agent",
    model="gemini-2.5-flash",
    instruction="Use time_tool whenever user asks about time/weather",
    tools=[time_tool]
)
