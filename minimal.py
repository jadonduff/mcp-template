# python minimal.py
##################################################
# Filename: server.py
# Author: Jadon Duff (jadonduff)
# Created: 8/17/2025
# Version: 1.0.0
##################################################
# Description: Minimal MCP server
# For usage with Agentic LLMs
##################################################

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("minimal-mcp")

@mcp.tool("tool")
def tool() -> str:
    """
    Return a hello-world message.

    :returns: The string "Hello, world!".
    :rtype: str
    """
    return "Hello, world!"


if __name__ == "__main__":
    mcp.run()