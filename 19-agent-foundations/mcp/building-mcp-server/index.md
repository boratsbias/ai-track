---
title: Building an MCP Server from Scratch
layout: default
---

# Building an MCP Server from Scratch

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/) · **Building an MCP Server from Scratch**

---

## Overview

Building an MCP server involves implementing the server-side of the protocol: defining tools, resources, and prompts, handling client requests, and choosing a transport. The official MCP SDKs (Python mcp, TypeScript @modelcontextprotocol/sdk) provide server frameworks that handle protocol details, letting you focus on tool implementation.

A basic MCP server defines tool handlers (functions that execute when the LLM calls them), registers them with the server instance, and runs the transport loop. Python servers use the FastMCP helper for rapid development with decorator-based tool registration. TypeScript servers use the Server class with similar handler registration.

Production MCP servers add authentication, input validation, error handling, logging, and rate limiting. They should be focused-a database MCP server exposes SQL tools, not unrelated API calls. Server design directly impacts agent reliability since the LLM depends on clear tool descriptions and consistent behavior.



## Code Example

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
def get_forecast(city: str) -> str:
    """Get weather forecast for a city."""
    return f"Sunny in {city}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

## Key Concepts

- **MCP Python SDK (mcp package)**: Official Python SDK with FastMCP for decorator-based server development
- **MCP TypeScript SDK**: @modelcontextprotocol/sdk for Node.js/TypeScript server implementation
- **Tool handler registration**: Defining functions with name, description, and schema that the server exposes
- **FastMCP decorators**: @mcp.tool() decorator for rapid Python MCP server development
- **Resource handlers**: Implementing list and read handlers for exposing data sources
- **Transport setup**: Configuring stdio or HTTP transport and running the server event loop
- **Input validation**: Validating tool parameters before execution to prevent errors reaching external systems
- **Focused server design**: One server per domain (database, filesystem, API) for maintainability and security

## Interview Questions

**Q: What are the core pieces you implement when building an MCP server?**
A: You define tools (and optionally resources and prompts), register handlers that execute when the LLM calls them, and run a transport loop—typically stdio for local clients or HTTP for remote access. The official SDKs handle protocol serialization so you focus on business logic and clear tool descriptions.

**Q: Why use FastMCP's decorator pattern in Python?**
A: Decorators like `@mcp.tool()` let you register functions with minimal boilerplate—the SDK derives names, descriptions, and schemas from your code. That speeds up prototyping while still producing well-formed tool definitions the LLM can reason about.

**Q: What production concerns go beyond a basic MCP server?**
A: You need authentication, input validation, structured error handling, logging, and rate limiting before exposing real systems. Servers should also stay focused—one domain per server—so tool descriptions stay clear and the blast radius of a bug stays small.

**Q: How does server design affect agent reliability?**
A: The LLM chooses tools based entirely on names, descriptions, and schemas you expose. Vague descriptions or inconsistent behavior cause wrong tool selection and failed calls. Treat tool metadata as part of your API contract, not an afterthought.


