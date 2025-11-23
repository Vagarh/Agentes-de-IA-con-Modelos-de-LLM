"""
Agentes de IA con Modelos de LLM
AI Agents with Large Language Models

Este paquete proporciona herramientas y componentes para construir agentes de IA
utilizando modelos de lenguaje de gran escala (LLM) con LangChain y LangGraph.
"""

__version__ = "0.1.0"
__author__ = "Vagarh"

from .config import Config
from .agents import SimpleAgent, SearchAgent, ToolAgent
from .tools import get_default_tools, create_search_tool, create_python_repl_tool

__all__ = [
    "Config",
    "SimpleAgent",
    "SearchAgent",
    "ToolAgent",
    "get_default_tools",
    "create_search_tool",
    "create_python_repl_tool",
]
