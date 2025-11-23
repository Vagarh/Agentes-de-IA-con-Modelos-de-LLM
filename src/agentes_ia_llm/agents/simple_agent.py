"""Simple agent implementation using LangChain."""

from typing import Optional
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_core.language_models import BaseLanguageModel
from langchain_openai import OpenAI


class SimpleAgent:
    """
    Simple agent for answering questions using a language model.

    This agent uses a basic prompt template and LLM chain to process queries.
    """

    def __init__(
        self,
        llm: Optional[BaseLanguageModel] = None,
        temperature: float = 0.7,
        prompt_template: Optional[str] = None
    ):
        """
        Initialize the simple agent.

        Args:
            llm: Language model instance. If None, uses OpenAI default.
            temperature: Temperature for the language model.
            prompt_template: Custom prompt template string.
        """
        # Initialize LLM
        if llm is None:
            self.llm = OpenAI(temperature=temperature)
        else:
            self.llm = llm

        # Create prompt template
        if prompt_template is None:
            prompt_template = (
                "You are a helpful assistant. Answer the following query: {query}"
            )

        self.prompt = PromptTemplate(
            input_variables=["query"],
            template=prompt_template
        )

        # Create LLM chain
        self.chain = LLMChain(llm=self.llm, prompt=self.prompt)

    def run(self, query: str) -> str:
        """
        Run the agent with a query.

        Args:
            query: User query string.

        Returns:
            Agent's response.
        """
        return self.chain.invoke({"query": query})

    def __call__(self, query: str) -> str:
        """Allow agent to be called directly."""
        return self.run(query)
