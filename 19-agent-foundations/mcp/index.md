---
title: MCP (Model Context Protocol)
layout: default
---

# MCP (Model Context Protocol)

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/)

---

## Overview

The Model Context Protocol (MCP) standardizes how AI applications connect to external data sources and tools. Instead of bespoke integrations per provider, MCP defines a universal interface for resources, tools, and prompts.

MCP is becoming the USB-C of AI tool integration-understanding it is essential for interoperable agent systems.

## Key Concepts

- Explain why MCP exists and the problem of fragmented tool integrations
- Describe MCP architecture: hosts, clients, servers, and transport layers
- Implement MCP primitives: resources, tools, prompts, and sampling
- Build MCP servers that expose tools and data to any MCP-compatible client
- Build MCP clients that connect to and orchestrate multiple MCP servers
- Apply MCP security best practices: authentication, authorization, input validation
- Deploy MCP in production with stdio, SSE, and streamable HTTP transports

## Topics

- [Why MCP Exists](./why-mcp-exists/)
- [MCP Architecture](./mcp-architecture/)
- [MCP Primitives](./mcp-primitives/)
- [MCP Transport Layer](./mcp-transport/)
- [Building an MCP Server from Scratch](./building-mcp-server/)
- [Building an MCP Client and Connecting to Servers](./building-mcp-client/)
- [MCP Security](./mcp-security/)
- [MCP in Production](./mcp-in-production/)
