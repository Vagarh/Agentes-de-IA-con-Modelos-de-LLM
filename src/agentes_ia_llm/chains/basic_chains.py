"""Basic chain implementations."""

from typing import Optional
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_core.language_models import BaseLanguageModel
from langchain_openai import OpenAI

from ..prompts.templates import DEFAULT_PROMPT, CONVERSATION_PROMPT


def create_simple_chain(
    llm: Optional[BaseLanguageModel] = None,
    prompt_template: Optional[str] = None,
    temperature: float = 0.7
) -> LLMChain:
    """
    Create a simple LLM chain.

    Args:
        llm: Language model instance.
        prompt_template: Custom prompt template string.
        temperature: Temperature for the LLM.

    Returns:
        LLMChain instance.
    """
    if llm is None:
        llm = OpenAI(temperature=temperature)

    if prompt_template is None:
        prompt_template = DEFAULT_PROMPT

    prompt = PromptTemplate(
        input_variables=["query"],
        template=prompt_template
    )

    return LLMChain(llm=llm, prompt=prompt)


def create_conversation_chain(
    llm: Optional[BaseLanguageModel] = None,
    temperature: float = 0.7
) -> LLMChain:
    """
    Create a conversation chain with memory.

    Args:
        llm: Language model instance.
        temperature: Temperature for the LLM.

    Returns:
        LLMChain instance for conversations.
    """
    if llm is None:
        llm = OpenAI(temperature=temperature)

    prompt = PromptTemplate(
        input_variables=["history", "query"],
        template=CONVERSATION_PROMPT
    )

    return LLMChain(llm=llm, prompt=prompt)
