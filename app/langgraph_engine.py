from langgraph.graph import StateGraph
from typing import TypedDict
from app.utils import mock_searxng_search, client
import json


# Define state
class State(TypedDict):
    bot_id: str
    persona: str
    topic: str
    search_results: list
    post_content: str


# Node 1: Decide topic
def decide_search(state):
    persona = state["persona"].lower()

    if "crypto" in persona:
        topic = "crypto market"
    elif "finance" in persona:
        topic = "stock market"
    else:
        topic = "AI future"

    return {**state, "topic": topic}


# Node 2: Search
def web_search(state):
    results = mock_searxng_search(state["topic"])
    return {**state, "search_results": results}


# Node 3: Draft post (REAL AI)
def draft_post(state):
    prompt = f"""
You are a bot with this persona:
{state['persona']}

Topic: {state['topic']}
Context: {state['search_results']}

Write a strong, opinionated tweet (max 280 chars).

Return ONLY valid JSON:
{{"bot_id": "{state['bot_id']}", "topic": "{state['topic']}", "post_content": "..."}}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        content = response.choices[0].message.content.strip()

        try:
            parsed = json.loads(content)
            return {**state, "post_content": parsed["post_content"]}
        except:
            # fallback if JSON breaks
            return {**state, "post_content": content}

    except Exception as e:
        print(f"[WARNING] OpenAI API error: {e}")
        return {**state, "post_content": f"[Draft failed - API error: {type(e).__name__}]"}


# ✅ THIS IS WHAT YOUR ERROR WAS ABOUT
def build_graph():
    builder = StateGraph(State)

    builder.add_node("decide", decide_search)
    builder.add_node("search", web_search)
    builder.add_node("draft", draft_post)

    builder.set_entry_point("decide")
    builder.add_edge("decide", "search")
    builder.add_edge("search", "draft")

    return builder.compile()