---
title: MCP Transport Layer
layout: default
---

# MCP Transport Layer

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/) · **MCP Transport Layer**

---

## Overview

MCP transport layers define how clients and servers communicate. The three transport mechanisms are stdio (standard input/output for local processes), SSE (Server-Sent Events for remote HTTP connections), and Streamable HTTP (the newer bidirectional HTTP transport replacing SSE). Transport choice depends on deployment: local tools use stdio, remote services use HTTP-based transports.

Stdio transport launches the MCP server as a subprocess and communicates via stdin/stdout JSON-RPC messages. This is the simplest and most common transport-used by Claude Desktop and Cursor for local MCP servers. SSE transport uses HTTP long-polling for server-to-client messages with separate POST endpoints for client-to-server messages.

Streamable HTTP (added in MCP spec 2025-03-26) consolidates bidirectional communication into a single HTTP endpoint, supporting both stateful sessions and stateless request-response patterns. It replaces SSE as the recommended remote transport.



## Key Concepts

- **Stdio transport**: Subprocess communication via stdin/stdout JSON-RPC; standard for local MCP servers
- **SSE transport**: Server-Sent Events over HTTP for remote servers; being superseded by Streamable HTTP
- **Streamable HTTP**: Modern bidirectional HTTP transport with single endpoint for request/response
- **JSON-RPC protocol**: All transports carry JSON-RPC 2.0 messages for method calls and notifications
- **Local vs. remote deployment**: Stdio for local tools; HTTP transports for network-accessible services
- **Connection lifecycle**: Initialization handshake, capability exchange, and graceful shutdown
- **Security considerations**: Stdio inherits OS process permissions; HTTP transports need authentication and TLS
- **Transport selection criteria**: Locality, security requirements, and deployment infrastructure determine transport choice


