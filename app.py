from mcp.server.fastmcp import FastMCP


server = FastMCP(name="sample-mcp-server")

# Example tool: greet a person
@server.tool()
def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to the MCP server."

# Tool: add two numbers
@server.tool()
def add_numbers(a: float, b: float) -> float:
    """
    Add two numbers and return the result.
    """
    return a + bub