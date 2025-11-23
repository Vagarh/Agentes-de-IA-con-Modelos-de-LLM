"""
Example: Simple Agent

This example demonstrates how to create and use a simple agent
that answers questions using a language model.
"""

from agentes_ia_llm import SimpleAgent
from agentes_ia_llm.config import get_config

def main():
    # Load configuration
    config = get_config()
    config.set_env_vars()

    # Create a simple agent
    agent = SimpleAgent(temperature=0.7)

    # Ask a question
    query = "What is the capital of France?"
    print(f"Query: {query}")

    response = agent.run(query)
    print(f"Response: {response}")

    # Ask another question
    query = "Explain what machine learning is in simple terms."
    print(f"\nQuery: {query}")

    response = agent.run(query)
    print(f"Response: {response}")


if __name__ == "__main__":
    main()
