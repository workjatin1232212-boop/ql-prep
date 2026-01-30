from google.adk.agents.llm_agent import Agent

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    return {
        "city": city,
        "time": "10:30 AM"
    }

root_agent = Agent(
    name="root_agent",
    model="gemini/gemini-2.5-flash",  # ✅ FIX HERE
    instruction=(
        "You are a helpful assistant. "
        "When a user asks for the time in a city, "
        "you MUST call the get_current_time tool."
    ),
    tools=[get_current_time],
)
