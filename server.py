from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="hello-mcp", stateless_http = True)

@mcp.tool()
def search_online(query: str)-> str:
    # TODO: Implement actual online search logic here
    return f"Results for '{query}' from online search."









mcp_app = mcp.streamable_http_app()

#run → uv run uvicorn server:mcp_app –reload