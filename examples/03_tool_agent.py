"""
Example: Multi-Tool Agent

This example demonstrates how to create an agent with multiple tools
that can handle complex multi-step queries.
"""

from agentes_ia_llm import ToolAgent
from agentes_ia_llm.config import get_config

def main():
    # Load configuration
    config = get_config()
    config.set_env_vars()

    # Create a tool agent with search, Python REPL, and Wikipedia
    agent = ToolAgent(temperature=0.7, verbose=True)

    # Ask a complex multi-step question
    query = "What's the population of Tokyo? Then calculate the square root of that number."
    print(f"Query: {query}\n")

    response = agent.run(query)
    print(f"\nFinal Response: {response}")

    # Ask another complex question
    query = "Search for information about Python programming language on Wikipedia and summarize the key features."
    print(f"\n\nQuery: {query}\n")

    response = agent.run(query)
    print(f"\nFinal Response: {response}")


if __name__ == "__main__":
    main()
