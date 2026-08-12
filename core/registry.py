from typing import Any, AsyncIterator, Callable, Dict

ToolHandler = Callable[[Dict[str, Any]], AsyncIterator[Dict[str, Any]]]

_tool_registry: Dict[str, Dict[str, Any]] = {}


def register_tool(name: str, description: str, handler: ToolHandler) -> None:
    _tool_registry[name] = {
        "description": description,
        "handler": handler,
    }


def get_tool(name: str) -> Dict[str, Any] | None:
    return _tool_registry.get(name)


def list_tools() -> list[Dict[str, str]]:
    return [
        {"name": name, "description": metadata["description"]}
        for name, metadata in _tool_registry.items()
    ]
