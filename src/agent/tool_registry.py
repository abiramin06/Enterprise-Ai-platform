from typing import Any, Callable


class ToolRegistry:
    """Stores available tools and executes registered tools."""

    def __init__(self):
        self.tools = {}

    def register(
        self,
        name: str,
        description: str,
        function: Callable,
        parameters: dict
    ):
        if name in self.tools:
            raise ValueError(f"Tool already registered: {name}")

        if not callable(function):
            raise TypeError("Tool function must be callable.")

        self.tools[name] = {
            "name": name,
            "description": description,
            "function": function,
            "parameters": parameters
        }

    def execute(self, name: str, arguments: dict) -> Any:
        if name not in self.tools:
            raise ValueError(f"Unknown tool: {name}")

        if not isinstance(arguments, dict):
            raise TypeError("Tool arguments must be a dictionary.")

        tool = self.tools[name]
        return tool["function"](**arguments)

    def get_tool_definitions(self):
        """Return tool descriptions without exposing Python functions."""
        return [
            {
                "name": tool["name"],
                "description": tool["description"],
                "parameters": tool["parameters"]
            }
            for tool in self.tools.values()
        ]