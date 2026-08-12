import asyncio

from core.registry import register_tool

async def run(body: dict):
    payload = str(body.get("input", ""))
    yield {"event": "progress", "data": "Revertendo texto."}
    await asyncio.sleep(0.3)
    reversed_text = payload[::-1]
    yield {"event": "result", "data": {"tool": "reverse", "output": reversed_text}}


register_tool(
    name="reverse",
    description="Reverte o texto de entrada com fluxo de progresso.",
    handler=run,
)
