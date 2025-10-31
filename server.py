import mcp
from mcp.server.fastmcp import FastMCP
app = FastMCP("Server")

@app.tool()

def greeting(name: str) -> str:
    return f"Hello, {name}!"

if __name__ == "__main__":
    app.run(transport="streamable-http")
