"""Search tools for AI agents."""

from typing import Optional
from langchain.agents import Tool
from langchain_community.tools import DuckDuckGoSearchRun


def create_search_tool(name: str = "Search", description: Optional[str] = None) -> Tool:
    """
    Create a DuckDuckGo search tool.

    Args:
        name: Name of the tool.
        description: Description of what the tool does.

    Returns:
        Tool instance for DuckDuckGo search.
    """
    if description is None:
        description = "Useful for searching the web for current information and answering questions about recent events."

    search = DuckDuckGoSearchRun()
    return Tool(
        name=name,
        func=search.run,
        description=description
    )


def create_tavily_tool(api_key: Optional[str] = None) -> Tool:
    """
    Create a Tavily search tool.

    Args:
        api_key: Tavily API key. If None, uses environment variable.

    Returns:
        Tool instance for Tavily search.
    """
    try:
        from langchain_community.tools.tavily_search import TavilySearchResults

        search = TavilySearchResults(api_key=api_key) if api_key else TavilySearchResults()
        return Tool(
            name="Tavily Search",
            func=search.run,
            description="Search engine optimized for comprehensive, accurate, and trusted results. Useful for answering questions about current events."
        )
    except ImportError:
        raise ImportError("tavily-python is required. Install with: pip install tavily-python")


def create_serpapi_tool(api_key: Optional[str] = None) -> Tool:
    """
    Create a SerpAPI search tool.

    Args:
        api_key: SerpAPI key. If None, uses environment variable.

    Returns:
        Tool instance for SerpAPI search.
    """
    try:
        from langchain_community.utilities import SerpAPIWrapper

        search = SerpAPIWrapper(serpapi_api_key=api_key) if api_key else SerpAPIWrapper()
        return Tool(
            name="Google Search",
            func=search.run,
            description="Useful for answering questions about current events using Google Search."
        )
    except ImportError:
        raise ImportError("google-search-results is required. Install with: pip install google-search-results")
