"""Search agent implementation."""

from typing import Optional, List
from langchain.agents import AgentType, initialize_agent
from langchain_core.language_models import BaseLanguageModel
from langchain_openai import OpenAI
from langchain.agents import Tool

from ..tools import create_search_tool


class SearchAgent:
    """
    Agent with search capabilities.

    This agent can search the web to answer questions about current events.
    """

    def __init__(
        self,
        llm: Optional[BaseLanguageModel] = None,
        temperature: float = 0.7,
        tools: Optional[List[Tool]] = None,
        verbose: bool = True
    ):
        """
        Initialize the search agent.

        Args:
            llm: Language model instance. If None, uses OpenAI default.
            temperature: Temperature for the language model.
            tools: List of tools. If None, uses default search tool.
            verbose: Whether to print agent reasoning.
        """
        # Initialize LLM
        if llm is None:
            self.llm = OpenAI(temperature=temperature)
        else:
            self.llm = llm

        # Setup tools
        if tools is None:
            self.tools = [create_search_tool()]
        else:
            self.tools = tools

        # Create agent
        self.agent = initialize_agent(
            self.tools,
            self.llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=verbose
        )

    def run(self, query: str) -> str:
        """
        Run the agent with a query.

        Args:
            query: User query string.

        Returns:
            Agent's response.
        """
        return self.agent.invoke({"input": query})

    def __call__(self, query: str) -> str:
        """Allow agent to be called directly."""
        return self.run(query)
