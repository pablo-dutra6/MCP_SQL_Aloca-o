from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse
import json

from core.registry import get_tool, list_tools
from core.sse import format_sse

# Import tools to ensure they register with the MCP tool registry.
import tools.echo  # noqa: F401
import tools.reverse  # noqa: F401
import tools.uppercase  # noqa: F401
import tools.compute  # noqa: F401

app = FastAPI(title="Fast MCP Server")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return JSONResponse(content={"status": "ok"}, status_code=200)

@app.get("/tools")
async def tools():
    return JSONResponse(content=list_tools(), status_code=200)

@app.post("/tool/{tool_name}")
async def invoke_tool(tool_name: str, request: Request):
    tool = get_tool(tool_name)
    if tool is None:
        raise HTTPException(status_code=404, detail=f"Tool '{tool_name}' not found.")

    try:
        body = await request.json()
    except json.JSONDecodeError:
        body = {}
    except Exception:
        body = {}

    async def event_generator():
        try:
            async for event in tool["handler"](body):
                yield format_sse(event)
        except Exception as error:
            yield format_sse({"event": "error", "data": {"message": str(error)}})

    return StreamingResponse(event_generator(), media_type="text/event-stream")
