from google.adk.agents.llm_agent import Agent
import pytz
from datetime import datetime

def get_curr_time(city:str):
    """Returns current time for a city."""
    zones = {
        "new york": "America/New_York",
        "london": "Europe/London",
        "india": "Asia/Kolkata"
    }
    
    tz = pytz.timezone(zones.get(city.lower(), "UTC"))
    return datetime.now(tz).strftime("%H:%M:%S")

root_agent=Agent(
    name='root_agent',
    instruction="""
    U must use get_curr_time tool 
    when asked for current time with a city
    """,
    model="gemini-2.5-flash",
    tools=[get_curr_time]
)