import asyncio

from core.registry import register_tool

async def run(body: dict):
    payload = str(body.get("input", ""))
    yield {"event": "progress", "data": "Convertendo texto para maiúsculas."}
    await asyncio.sleep(0.2)
    yield {"event": "result", "data": {"tool": "uppercase", "output": payload.upper()}}


register_tool(
    name="uppercase",
    description="Converte texto de entrada para maiúsculas com evento de progresso.",
    handler=run,
)
