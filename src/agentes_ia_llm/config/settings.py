"""Configuration settings for AI agents."""

import os
from typing import Optional
from dotenv import load_dotenv


class Config:
    """Configuration class for managing API keys and settings."""

    def __init__(self, env_file: Optional[str] = None):
        """
        Initialize configuration.

        Args:
            env_file: Path to .env file. If None, uses default .env in project root.
        """
        if env_file:
            load_dotenv(env_file)
        else:
            load_dotenv()

        # API Keys
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.google_api_key = os.getenv("GOOGLE_API_KEY")
        self.tavily_api_key = os.getenv("TAVILY_API_KEY")
        self.serpapi_api_key = os.getenv("SERPAPI_API_KEY")
        self.pinecone_api_key = os.getenv("PINECONE_API_KEY")

        # Model settings
        self.default_model = os.getenv("DEFAULT_MODEL", "gpt-3.5-turbo")
        self.temperature = float(os.getenv("TEMPERATURE", "0.7"))
        self.max_tokens = int(os.getenv("MAX_TOKENS", "2000"))

        # Agent settings
        self.verbose = os.getenv("VERBOSE", "true").lower() == "true"
        self.max_iterations = int(os.getenv("MAX_ITERATIONS", "10"))

    def validate(self) -> bool:
        """
        Validate that required API keys are set.

        Returns:
            True if at least one LLM API key is configured.

        Raises:
            ValueError: If no LLM API keys are configured.
        """
        if not self.openai_api_key and not self.google_api_key:
            raise ValueError(
                "At least one LLM API key must be configured "
                "(OPENAI_API_KEY or GOOGLE_API_KEY)"
            )
        return True

    def set_env_vars(self) -> None:
        """Set environment variables from config."""
        if self.openai_api_key:
            os.environ["OPENAI_API_KEY"] = self.openai_api_key
        if self.google_api_key:
            os.environ["GOOGLE_API_KEY"] = self.google_api_key
        if self.tavily_api_key:
            os.environ["TAVILY_API_KEY"] = self.tavily_api_key
        if self.serpapi_api_key:
            os.environ["SERPAPI_API_KEY"] = self.serpapi_api_key
        if self.pinecone_api_key:
            os.environ["PINECONE_API_KEY"] = self.pinecone_api_key


# Global config instance
_config: Optional[Config] = None


def get_config(env_file: Optional[str] = None) -> Config:
    """
    Get or create global config instance.

    Args:
        env_file: Path to .env file.

    Returns:
        Config instance.
    """
    global _config
    if _config is None:
        _config = Config(env_file)
    return _config
