import asyncio
import re

from core.registry import register_tool

async def run(body: dict):
    expression = str(body.get("input", ""))
    yield {"event": "progress", "data": "Validando expressão."}
    await asyncio.sleep(0.2)
    sanitized = re.sub(r"[^0-9\+\-\*/\(\)\.\s]", "", expression)

    try:
        result = eval(sanitized, {"__builtins__": {}}, {})
        yield {"event": "result", "data": {"tool": "compute", "expression": expression, "output": result}}
    except Exception as error:
        yield {"event": "error", "data": {"tool": "compute", "message": "Expression evaluation failed.", "error": str(error)}}


register_tool(
    name="compute",
    description="Avalia expressão aritmética simples e retorna resultado em streaming.",
    handler=run,
)
