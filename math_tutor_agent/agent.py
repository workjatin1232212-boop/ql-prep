from google.adk.agents.llm_agent import Agent

def add(a,b):
    "Use this for adding two integers"
    return a+b

def sub(a,b):
    "Use this for subtracting two integers"
    return a-b

def multiply(a,b):
    "Use this for multiplying two integers"
    return a*b

def divide(a,b):
    "Use this for dividing two integers"
    return a/b

root_agent=Agent(
    name="root_agent",
    model="gemini-2.5-flash",
    instruction="""
    Must use for adding two integers add,
    for subtracting sub, for multiply use multiply
    and for divide use divide
    """,
    tools=[add,sub,multiply,divide]
)