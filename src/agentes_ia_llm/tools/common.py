"""Common tool utilities."""

from typing import List
from langchain.agents import Tool, load_tools
from langchain_core.language_models import BaseLanguageModel

from .search_tools import create_search_tool
from .python_tools import create_python_repl_tool


def get_default_tools(llm: BaseLanguageModel = None, include_search: bool = True,
                     include_python: bool = True, include_wikipedia: bool = True) -> List[Tool]:
    """
    Get a default set of tools for AI agents.

    Args:
        llm: Language model instance (required for some tools).
        include_search: Whether to include search tool.
        include_python: Whether to include Python REPL tool.
        include_wikipedia: Whether to include Wikipedia tool.

    Returns:
        List of Tool instances.
    """
    tools = []

    # Add search tool
    if include_search:
        try:
            tools.append(create_search_tool())
        except Exception as e:
            print(f"Warning: Could not load search tool: {e}")

    # Add Python REPL
    if include_python:
        try:
            tools.append(create_python_repl_tool())
        except Exception as e:
            print(f"Warning: Could not load Python REPL tool: {e}")

    # Add Wikipedia
    if include_wikipedia:
        try:
            wiki_tools = load_tools(["wikipedia"])
            tools.extend(wiki_tools)
        except Exception as e:
            print(f"Warning: Could not load Wikipedia tool: {e}")

    return tools
