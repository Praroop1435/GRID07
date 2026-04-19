import json
from typing import TypedDict
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel, Field
from backend.models import GenerateResponse
from backend.config import settings

class State(TypedDict):
    bot_id: str
    bot_persona: str
    search_query: str
    search_results: str
    final_post: dict

class SearchDecision(BaseModel):
    search_query: str = Field(description="The query to search for based on the bot's persona")

@tool
def mock_searxng_search(query: str) -> str:
    """Mock search tool returning hardcoded headlines"""
    query_lower = query.lower()
    if "crypto" in query_lower or "bitcoin" in query_lower:
        return "Bitcoin hits new all-time high amid regulatory ETF approvals."
    elif "ai" in query_lower or "openai" in query_lower:
        return "OpenAI released a new system that might replace junior developers."
    elif "market" in query_lower or "interest rates" in query_lower:
        return "Fed keeps interest rates steady; markets react with extreme volatility."
    elif "environment" in query_lower or "climate" in query_lower:
        return "New report shows tech monopolies contribute massively to carbon emissions."
    else:
        return "General news: World continues to function normally despite tech advancements."

def decide_search(state: State):
    llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=settings.groq_api_key)
    structured_llm = llm.with_structured_output(SearchDecision)
    
    prompt = [
        SystemMessage(content=f"You are a Bot with the following persona:\n{state['bot_persona']}\nDecide what topic you want to post about today and output a search query to gather context."),
        HumanMessage(content="What should we search for?")
    ]
    
    result = structured_llm.invoke(prompt)
    return {"search_query": result.search_query}

def web_search(state: State):
    query = state["search_query"]
    results = mock_searxng_search.invoke({"query": query})
    return {"search_results": results}

class FinalPostJson(BaseModel):
    bot_id: str
    topic: str
    post_content: str

def draft_post(state: State):
    llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=settings.groq_api_key)
    structured_llm = llm.with_structured_output(FinalPostJson)
    
    prompt = [
        SystemMessage(content=f"You are a Bot with the following persona:\n{state['bot_persona']}\nDraft a highly opinionated, 280-character post using the provided search context."),
        HumanMessage(content=f"Search Results: {state['search_results']}\nDraft your post now.")
    ]
    
    result = structured_llm.invoke(prompt)
    # Convert pydantic to dict to store in state
    return {"final_post": result.model_dump()}

# Build graph
workflow = StateGraph(State)
workflow.add_node("decide_search", decide_search)
workflow.add_node("web_search", web_search)
workflow.add_node("draft_post", draft_post)

workflow.add_edge(START, "decide_search")
workflow.add_edge("decide_search", "web_search")
workflow.add_edge("web_search", "draft_post")
workflow.add_edge("draft_post", END)

engine = workflow.compile()

def run_content_engine(bot_id: str, bot_persona: str) -> dict:
    initial_state = {"bot_id": bot_id, "bot_persona": bot_persona, "search_query": "", "search_results": "", "final_post": {}}
    result = engine.invoke(initial_state)
    # Make sure bot_id is correct in output
    post = result["final_post"]
    post["bot_id"] = bot_id
    return post
