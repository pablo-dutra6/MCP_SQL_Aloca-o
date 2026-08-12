param(
    [int]$Port = 8080
)

Write-Host "Starting Fast MCP server on http://localhost:$Port"

python main.py --port $Port
