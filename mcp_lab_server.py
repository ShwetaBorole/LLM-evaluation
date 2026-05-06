from mcp.server.fastmcp import FastMCP
from collections import deque
import json
import os
import httpx

mcp_server = FastMCP("HardwareLab")

@mcp_server.tool()
async def get_app_logs(app_name: str) -> str:
    """Surgically fetches only the 5 most recent lines from a specific app log."""
    filename = f"{app_name}.log"
    if not os.path.exists(filename):
        return f"Error: {filename} not found."
    
    with open(filename, 'r') as f:
        # Memory-efficient tail using deque
        last_5 = deque(f, 5)
    return json.dumps({"app": app_name, "recent_lines": [line.strip() for line in last_5]})

@mcp_server.tool()
async def get_reference_temp(city: str = "Sammamish") -> str:
    """Fetches real-world temperature as a calibration standard."""
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"https://wttr.in/{city}?format=%t")
        return f"Current Reference for {city}: {resp.text.strip()}"

if __name__ == "__main__":
    # Change this line in mcp_lab_server.py
    mcp_server.run()
