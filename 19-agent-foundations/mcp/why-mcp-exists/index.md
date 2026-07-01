---
title: Why MCP Exists
layout: default
---

# Why MCP Exists

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/) · **Why MCP Exists**

---

## Overview

The Model Context Protocol (MCP) exists to solve the N×M integration problem in AI agents: N LLM applications each needing custom integrations with M external tools and data sources. Before MCP, every agent framework built its own connectors for databases, APIs, file systems, and services-resulting in duplicated effort, inconsistent interfaces, and vendor lock-in.

MCP provides a universal standard for connecting LLM applications to external resources. A tool provider builds one MCP server, and any MCP-compatible client (Claude Desktop, Cursor, custom agents) can discover and use its tools, resources, and prompts without custom integration code. This is analogous to how USB standardized hardware connections or how LSP standardized editor-language integrations.

Anthropic introduced MCP as an open standard, and it has been adopted by OpenAI, Google, Microsoft, and the broader agent ecosystem. MCP doesn't replace function calling-it standardizes what tools are available and how they're accessed, while function calling remains the mechanism by which LLMs invoke those tools.



## Key Concepts

- **N×M integration problem**: Without MCP, every agent app needs custom code for every tool/data source
- **Universal connector standard**: One MCP server works with any MCP-compatible client application
- **Open protocol**: Anthropic-created, community-driven standard adopted across the AI ecosystem
- **Analogy to LSP/USB**: Standardizing the interface layer between agents and external resources
- **Tool provider perspective**: Build one MCP server, reach all compatible agent applications
- **Agent developer perspective**: Connect to any MCP server without writing custom integration code
- **Complements function calling**: MCP standardizes tool discovery and access; function calling handles LLM invocation
- **Ecosystem growth**: Rapidly expanding library of MCP servers for databases, APIs, browsers, and dev tools

## Interview Questions

**Q: What problem does MCP solve that function calling alone does not?**
A: Function calling tells an LLM how to invoke tools, but every agent app still needs custom integration code for each data source or API. MCP standardizes discovery and access so one server works with any compatible client. You build the connector once instead of rebuilding it for every framework and vendor.

**Q: How is MCP similar to LSP or USB?**
A: All three define a standard interface layer so many consumers can plug into many providers without bespoke wiring. LSP let any editor talk to any language server; USB unified hardware connections. MCP does the same for agents and external tools—one protocol, many clients and servers.

**Q: Does MCP replace function calling in agent architectures?**
A: No—they operate at different layers. MCP standardizes which tools exist, how they're described, and how clients connect to them. Function calling remains the mechanism the LLM uses to decide when and how to invoke those tools during a conversation.

**Q: Why would a tool provider invest in building an MCP server?**
A: One well-built server reaches every MCP-compatible client—IDEs, chat apps, and custom agents—without maintaining separate integrations per platform. That reduces duplicated engineering effort and expands the provider's reach as the MCP ecosystem grows.


