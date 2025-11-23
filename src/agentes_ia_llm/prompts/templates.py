"""Prompt template definitions."""

from langchain.prompts import PromptTemplate
from typing import Optional

# Default assistant prompt
DEFAULT_PROMPT = """You are a helpful AI assistant. Answer the following query accurately and concisely.

Query: {query}

Answer:"""

# Search-focused prompt
SEARCH_PROMPT = """You are a research assistant with access to search tools.
Use the available tools to find accurate and up-to-date information to answer the query.

Query: {query}

Search for relevant information and provide a comprehensive answer."""

# Analysis prompt
ANALYSIS_PROMPT = """You are an analytical AI assistant. Analyze the following query carefully and provide a detailed, well-reasoned response.

Query: {query}

Analysis:"""

# Conversation prompt
CONVERSATION_PROMPT = """You are a conversational AI assistant. Engage with the user in a natural, helpful manner.

Previous conversation:
{history}

User: {query}


def get_prompt_template(prompt_type: str = "default") -> PromptTemplate:
    """
    Get a prompt template by type.

    Args:
        prompt_type: Type of prompt ("default", "search", "analysis", "conversation").

    Returns:
        PromptTemplate instance.

    Raises:
        ValueError: If prompt_type is not recognized.
    """
    templates = {
        "default": (DEFAULT_PROMPT, ["query"]),
        "search": (SEARCH_PROMPT, ["query"]),
        "analysis": (ANALYSIS_PROMPT, ["query"]),
        "conversation": (CONVERSATION_PROMPT, ["history", "query"])
    }

    if prompt_type not in templates:
        raise ValueError(
            f"Unknown prompt type: {prompt_type}. "
            f"Available types: {list(templates.keys())}"
        )

    template, variables = templates[prompt_type]
    return PromptTemplate(input_variables=variables, template=template)

