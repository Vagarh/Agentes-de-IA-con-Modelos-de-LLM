"""Python execution tools for AI agents."""

from langchain.agents import Tool


def create_python_repl_tool() -> Tool:
    """
    Create a Python REPL tool for executing Python code.

    Returns:
        Tool instance for Python code execution.
    """
    try:
        from langchain_experimental.tools import PythonAstREPLTool

        python_repl = PythonAstREPLTool()
        return Tool(
            name="Python REPL",
            func=python_repl.run,
            description=(
                "A Python shell. Use this to execute python commands. "
                "Input should be a valid python command. "
                "Useful for performing calculations and data manipulations."
            )
        )
    except ImportError:
        raise ImportError(
            "langchain_experimental is required. Install with: pip install langchain-experimental"
        )
