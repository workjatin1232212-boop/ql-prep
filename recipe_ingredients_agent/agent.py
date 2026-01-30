from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.agent_tool import AgentTool

recipe_finder=LlmAgent(
    name="recipe_finder",
    model="gemini-2.5-flash",
    instruction="""User will provide u list of ingredients u need to suggest some recipes from those ingredients atleast 1 recipe should be suggested"""   
)

check_recipe=LlmAgent(
    name="check_recipe",
    model="gemini-2.5-flash",
    instruction="U need to check if the recipe provided is feasible with given list of ingredients ignore: oil, spices etc"
)

recipe_finder_tool=AgentTool(recipe_finder)
check_recipe_tool=AgentTool(check_recipe)

root_agent=LlmAgent(
    name="root_agent",
    model="gemini-2.5-flash",
    instruction="""
    1.When User provide list of ingredient use recipe_finder_tool
    2. Check the provide recipe is feasible use check_recipe_tool
    """,
    tools=[recipe_finder_tool,check_recipe_tool]
)