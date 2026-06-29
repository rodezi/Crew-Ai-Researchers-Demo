from crewai.tools import tool
from duckduckgo_search import DDGS


@tool("DuckDuckGo Web Search")
def duckduckgo_search(query: str) -> str:
    """Searches the web using DuckDuckGo. Use this to find current and relevant
    information on any topic. Returns titles, URLs, and summaries of results."""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))
    if not results:
        return "No results found for the given query."
    output = []
    for r in results:
        output.append(f"Title: {r['title']}\nURL: {r['href']}\nSummary: {r['body']}")
    return "\n\n---\n\n".join(output)
