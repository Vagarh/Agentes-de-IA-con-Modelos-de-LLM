"""
Example: Search Agent

This example demonstrates how to create an agent with search capabilities
that can answer questions about current events.
"""

from agentes_ia_llm import SearchAgent
from agentes_ia_llm.config import get_config

def main():
    # Load configuration
    config = get_config()
    config.set_env_vars()

    # Create a search agent
    agent = SearchAgent(temperature=0.7, verbose=True)

    # Ask a question that requires current information
    query = "What are the latest developments in AI technology?"
    print(f"Query: {query}\n")

    response = agent.run(query)
    print(f"\nFinal Response: {response}")


if __name__ == "__main__":
    main()
