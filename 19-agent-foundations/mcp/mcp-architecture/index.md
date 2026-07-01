---
title: MCP Architecture
layout: default
---

# MCP Architecture

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/) · **MCP Architecture**

---

## Overview

MCP follows a client-server architecture where MCP clients (LLM applications like Claude Desktop, Cursor, or custom agents) connect to MCP servers (tool and data providers) through standardized transport layers. Each server exposes capabilities-tools, resources, and prompts-that clients discover and utilize during agent execution.

The architecture separates concerns cleanly: servers own data access and tool implementation, clients own LLM interaction and orchestration, and the protocol defines how they communicate. A single client can connect to multiple servers simultaneously, aggregating tools from a database server, filesystem server, and API server into one unified tool pool for the LLM.

MCP servers are lightweight, focused processes-a PostgreSQL MCP server exposes SQL tools, a GitHub MCP server exposes repo tools. This modularity lets teams deploy, update, and secure each integration point independently.



## Key Concepts

- **Client-server model**: MCP clients (agents) connect to MCP servers (tool providers) via the protocol
- **Multi-server aggregation**: One client connects to multiple servers, combining all tools into a unified pool
- **Capability discovery**: Clients query servers at connection time to learn available tools, resources, and prompts
- **Process isolation**: Each MCP server runs as a separate process with its own security boundary
- **Modular deployment**: Add, remove, or update servers without modifying the client application
- **Transport layer**: Communication via stdio (local), SSE, or Streamable HTTP depending on deployment
- **Server specialization**: Each server focuses on one domain (database, filesystem, API) for maintainability
- **Client responsibilities**: LLM interaction, tool call routing, result aggregation, and conversation management


