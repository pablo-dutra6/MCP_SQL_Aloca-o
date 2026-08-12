import asyncio

from core.registry import register_tool

async def run(body: dict):
    payload = str(body.get("input", ""))
    yield {"event": "progress", "data": "Received payload."}
    await asyncio.sleep(0.2)
    yield {"event": "progress", "data": "Echoing input."}
    await asyncio.sleep(0.2)
    yield {"event": "result", "data": {"tool": "echo", "output": payload}}


register_tool(
    name="echo",
    description="Repete a entrada e envia progresso de fluxo.",
    handler=run,
)
