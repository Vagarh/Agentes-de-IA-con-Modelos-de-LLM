"""
Example: Custom Tools

This example demonstrates how to create and use custom tools with an agent.
"""

from langchain.agents import Tool
from agentes_ia_llm import ToolAgent
from agentes_ia_llm.config import get_config
from agentes_ia_llm.tools import create_search_tool, create_python_repl_tool


def custom_calculator(expression: str) -> str:
    """Simple calculator function."""
    try:
        result = eval(expression)
        return f"The result is: {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"


def main():
    # Load configuration
    config = get_config()
    config.set_env_vars()

    # Create custom tool
    calculator_tool = Tool(
        name="Calculator",
        func=custom_calculator,
        description="Useful for performing basic mathematical calculations. Input should be a valid Python mathematical expression."
    )

    # Create agent with custom and default tools
    tools = [
        calculator_tool,
        create_search_tool(),
        create_python_repl_tool()
    ]

    agent = ToolAgent(tools=tools, temperature=0.7, verbose=True)

    # Use the custom calculator tool
    query = "Calculate 15 * 23 + 100"
    print(f"Query: {query}\n")

    response = agent.run(query)
    print(f"\nFinal Response: {response}")


if __name__ == "__main__":
    main()
