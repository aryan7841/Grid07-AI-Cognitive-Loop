import os
from dotenv import load_dotenv

load_dotenv()

# Ab aap key ko aise use kar sakte hain
api_key = os.getenv("GROQ_API_KEY")
import json
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_core.tools import tool

@tool
def mock_searxng_search(query: str):
    """Returns hardcoded news based on keywords."""
    query_lower = query.lower()
    if "crypto" in query_lower:
        return "Bitcoin hits new all-time high amid regulatory ETF approvals."
    elif "ai" in query_lower:
        return "New AI model Llama-4 rumored to surpass human reasoning."
    elif "finance" in query_lower or "market" in query_lower:
        return "Stock markets rally as inflation cools down faster than expected."
    else:
        return "Global tech summit discusses the future of decentralized systems."

class AgentState(TypedDict):
    persona: str
    bot_id: str
    topic: str
    search_results: str
    post_content: str

def decide_search_node(state: AgentState):
    print(f"--- {state['bot_id']} is deciding what to post ---")
    return {"topic": "AI and future of work"}

def web_search_node(state: AgentState):
    print(f"--- Searching news for: {state['topic']} ---")
    results = mock_searxng_search.invoke(state['topic'])
    return {"search_results": results}

def draft_post_node(state: AgentState):
    print("--- Drafting the final post ---")
    content = f"[{state['bot_id']}] Just saw this: {state['search_results']} #Tech #Future"
    return {"post_content": content}

workflow = StateGraph(AgentState)

workflow.add_node("decide", decide_search_node)
workflow.add_node("search", web_search_node)
workflow.add_node("draft", draft_post_node)

workflow.set_entry_point("decide")
workflow.add_edge("decide", "search")
workflow.add_edge("search", "draft")
workflow.add_edge("draft", END)

app = workflow.compile()

inputs = {
    "bot_id": "Bot A", 
    "persona": "Tech Maximalist: Highly optimistic about AI and Elon Musk."
}

final_output = app.invoke(inputs)

result_json = {
    "bot_id": final_output["bot_id"],
    "topic": final_output["topic"],
    "post_content": final_output["post_content"]
}

print("\nFINAL JSON OUTPUT:")
print(json.dumps(result_json, indent=4))