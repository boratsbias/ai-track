---
title: Building an MCP Client and Connecting to Servers
layout: default
---

# Building an MCP Client and Connecting to Servers

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/) · **Building an MCP Client and Connecting to Servers**

---

## Overview

Building an MCP client connects your agent application to one or more MCP servers, discovering their capabilities and routing tool calls during agent execution. The client handles server lifecycle (starting stdio subprocesses or connecting to HTTP endpoints), capability discovery, and protocol-level communication.

Client implementation follows a pattern: connect to servers, call initialize and list capabilities, convert MCP tools to LLM function calling format, and route tool calls back to the appropriate server during agent execution. The MCP Python and TypeScript SDKs provide ClientSession classes that manage connections and protocol messages.

Multi-server clients maintain a registry mapping tool names to their source servers, enabling transparent routing when the LLM calls any tool. Clients also handle connection failures, server restarts, and capability changes gracefully.



## Key Concepts

- **ClientSession**: SDK class managing connection, initialization, and communication with an MCP server
- **Server lifecycle management**: Starting stdio subprocesses or establishing HTTP connections to servers
- **Capability discovery**: Calling tools/list, resources/list, prompts/list on connect to learn server capabilities
- **Tool format conversion**: Translating MCP tool definitions to LLM provider function calling format
- **Tool call routing**: Directing LLM tool calls to the correct MCP server based on tool name registry
- **Multi-server registry**: Mapping tool names to source servers when connected to multiple MCP servers
- **Connection error handling**: Graceful degradation when servers are unavailable or return errors
- **Resource reading**: Fetching resource content from servers to inject into LLM context


