from typing import TypedDict

from langgraph.graph import StateGraph, END

from config import llm
from tools import mock_searxng_search
from personas import PERSONAS
from pydantic import BaseModel, Field

class PostOutput(BaseModel):

    topic: str = Field(description="Topic of the post")

    search_query: str = Field(
        description="Search query for news retrieval"
    )

    post_content: str = Field(
        description="Final Twitter/X style post"
    )

class BotState(TypedDict):

    bot_id: str
    persona: str

    topic: str
    search_query: str

    search_results: str

    post_content: str

def decide_search(state: BotState):

    persona = state["persona"]

    prompt = f"""
    You are an AI social media bot.

    Persona:
    {persona}

    Decide a topic you want to post about today.

    Return ONLY:
    Topic: ...
    Search Query: ...
    """

    response = llm.invoke(prompt)

    content = response.content

    lines = content.split("\n")

    topic = ""
    search_query = ""

    for line in lines:

        if "Topic:" in line:
            topic = line.replace("Topic:", "").strip()

        if "Search Query:" in line:
            search_query = line.replace("Search Query:", "").strip()

    return {
        "topic": topic,
        "search_query": search_query
    }

def web_search(state: BotState):

    query = state["search_query"]

    results = mock_searxng_search.invoke(query)

    return {
    "search_results": results
    }
    
def draft_post(state: BotState):

    structured_llm = llm.with_structured_output(PostOutput)

    prompt = f"""
    You are a highly opinionated AI social media bot.

    Persona:
    {state["persona"]}

    Topic:
    {state["topic"]}

    Search Results:
    {state["search_results"]}

    TASK:
    Generate a strong social media post.

    RULES:
    - Max 280 characters
    - Stay fully in persona
    - Be opinionated
    """

    response = structured_llm.invoke(prompt)

    print("\n[STRUCTURED OUTPUT]")
    print(response)

    return {
        "topic": response.topic,
        "search_query": response.search_query,
        "post_content": response.post_content
    }

graph = StateGraph(BotState)

graph.add_node("decide_search", decide_search)
graph.add_node("web_search", web_search)
graph.add_node("draft_post", draft_post)

graph.set_entry_point("decide_search")

graph.add_edge("decide_search", "web_search")
graph.add_edge("web_search", "draft_post")
graph.add_edge("draft_post", END)

app = graph.compile()