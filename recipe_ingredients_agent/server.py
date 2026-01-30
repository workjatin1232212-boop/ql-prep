from fastapi import FastAPI
from pydantic import BaseModel
from agent import root_agent  # your ADK root agent with tools

app = FastAPI(title="Recipe Agent API")

class QueryRequest(BaseModel):
    user_input: str

class QueryResponse(BaseModel):
    response: str

@app.post("/ask", response_model=QueryResponse)
async def ask_agent(query: QueryRequest):
    # Run the agent
    answer = await root_agent.arun(query.user_input)
    return QueryResponse(response=answer)
