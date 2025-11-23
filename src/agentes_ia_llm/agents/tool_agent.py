"""Multi-tool agent implementation."""

from typing import Optional, List
from langchain.agents import AgentType, initialize_agent, AgentExecutor
from langchain_core.language_models import BaseLanguageModel
from langchain_openai import OpenAI
from langchain.agents import Tool

from ..tools import get_default_tools


class ToolAgent:
    """
    Agent with multiple tools for complex tasks.

    This agent can use search, Python REPL, Wikipedia, and other tools
    to answer complex multi-step queries.
    """

    def __init__(
        self,
        llm: Optional[BaseLanguageModel] = None,
        temperature: float = 0.7,
        tools: Optional[List[Tool]] = None,
        agent_type: AgentType = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose: bool = True,
        max_iterations: int = 10
    ):
        """
        Initialize the tool agent.

        Args:
            llm: Language model instance. If None, uses OpenAI default.
            temperature: Temperature for the language model.
            tools: List of tools. If None, uses default tools.
            agent_type: Type of agent to create.
            verbose: Whether to print agent reasoning.
            max_iterations: Maximum number of iterations for the agent.
        """
        # Initialize LLM
        if llm is None:
            self.llm = OpenAI(temperature=temperature)
        else:
            self.llm = llm

        # Setup tools
        if tools is None:
            self.tools = get_default_tools(
                llm=self.llm,
                include_search=True,
                include_python=True,
                include_wikipedia=True
            )
        else:
            self.tools = tools

        # Create agent
        self.agent: AgentExecutor = initialize_agent(
            self.tools,
            self.llm,
            agent=agent_type,
            verbose=verbose,
            max_iterations=max_iterations,
            handle_parsing_errors=True
        )

    def run(self, query: str) -> str:
        """
        Run the agent with a query.

        Args:
            query: User query string.

        Returns:
            Agent's response.
        """
        result = self.agent.invoke({"input": query})
        return result.get("output", str(result))

    def __call__(self, query: str) -> str:
        """Allow agent to be called directly."""
        return self.run(query)

    def add_tool(self, tool: Tool) -> None:
        """
        Add a new tool to the agent.

        Args:
            tool: Tool to add.
        """
        self.tools.append(tool)
        # Reinitialize agent with new tools
        self.agent = initialize_agent(
            self.tools,
            self.llm,
            agent=self.agent.agent.agent_type,
            verbose=self.agent.verbose,
            max_iterations=self.agent.max_iterations
        )
