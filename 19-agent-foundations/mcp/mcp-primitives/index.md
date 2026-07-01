---
title: MCP Primitives
layout: default
---

# MCP Primitives

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/) · **MCP Primitives**

---

## Overview

MCP defines three core primitives that servers expose to clients: Tools, Resources, and Prompts. Tools are executable functions the LLM can call (search database, create file, send message). Resources are readable data sources the LLM can access (file contents, database schemas, API documentation). Prompts are reusable prompt templates that servers provide for common workflows.

Tools map directly to function calling-they have names, descriptions, and input schemas. When an LLM decides to call a tool, the client routes the call to the appropriate MCP server, which executes it and returns the result. Resources are accessed differently: the client can list available resources and read their contents to inject into the LLM context. Prompts provide pre-built templates that combine instructions with resource references.

Understanding these three primitives is key to designing MCP servers. Not everything should be a tool-read-only data is better exposed as resources, and common workflows benefit from prompt templates.



## Key Concepts

- **Tools**: Executable functions with input schemas that the LLM invokes via function calling
- **Resources**: Readable data sources (files, schemas, docs) listed and accessed by URI
- **Prompts**: Reusable prompt templates with arguments for common server-specific workflows
- **Tool → function calling mapping**: MCP tools translate directly to LLM function calling tool definitions
- **Resource URIs**: Identifiers like file:///path or db://schema/table for accessing resource content
- **Prompt arguments**: Parameterized templates the client fills before sending to the LLM
- **Discovery protocol**: Clients call tools/list, resources/list, and prompts/list to discover capabilities
- **Primitive selection**: Use tools for actions, resources for read-only data, prompts for workflow templates


