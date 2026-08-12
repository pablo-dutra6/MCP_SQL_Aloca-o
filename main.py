import argparse
import os

import uvicorn

from app import app


def parse_args() -> int:
    parser = argparse.ArgumentParser(description="Run the Fast MCP server.")
    parser.add_argument("--port", type=int, default=int(os.getenv("PORT", "8080")))
    args = parser.parse_args()
    return args.port


if __name__ == "__main__":
    port = parse_args()
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=True)
