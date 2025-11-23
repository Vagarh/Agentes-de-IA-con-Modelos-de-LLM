"""Utility functions for AI agents."""

import os
from typing import Optional


def setup_api_keys(
    openai_key: Optional[str] = None,
    google_key: Optional[str] = None,
    tavily_key: Optional[str] = None,
    serpapi_key: Optional[str] = None,
    pinecone_key: Optional[str] = None
) -> None:
    """
    Set up API keys in environment variables.

    Args:
        openai_key: OpenAI API key.
        google_key: Google API key.
        tavily_key: Tavily API key.
        serpapi_key: SerpAPI key.
        pinecone_key: Pinecone API key.
    """
    if openai_key:
        os.environ["OPENAI_API_KEY"] = openai_key
    if google_key:
        os.environ["GOOGLE_API_KEY"] = google_key
    if tavily_key:
        os.environ["TAVILY_API_KEY"] = tavily_key
    if serpapi_key:
        os.environ["SERPAPI_API_KEY"] = serpapi_key
    if pinecone_key:
        os.environ["PINECONE_API_KEY"] = pinecone_key


def validate_api_key(key_name: str) -> bool:
    """
    Validate that an API key is set in environment.

    Args:
        key_name: Name of the environment variable.

    Returns:
        True if key is set and non-empty.
    """
    key = os.getenv(key_name)
    return key is not None and len(key) > 0


def get_api_key(key_name: str, required: bool = False) -> Optional[str]:
    """
    Get an API key from environment.

    Args:
        key_name: Name of the environment variable.
        required: If True, raises ValueError if key is not set.

    Returns:
        API key value or None.

    Raises:
        ValueError: If required is True and key is not set.
    """
    key = os.getenv(key_name)
    if required and not key:
        raise ValueError(f"Required API key '{key_name}' is not set in environment")
    return key
