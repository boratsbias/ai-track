---
title: MCP Security
layout: default
---

# MCP Security

[Home](/) · [Module 19](/19-agent-foundations/) · [MCP (Model Context Protocol)](/19-agent-foundations/mcp/) · **MCP Security**

---

## Overview

MCP security addresses the unique risks of connecting LLM agents to external tools and data sources through a standardized protocol. MCP servers often have access to sensitive systems-databases, filesystems, APIs-and a compromised or malicious server can exfiltrate data, execute unauthorized actions, or inject instructions into the agent context.

Key security concerns include server trust (which servers are allowed to connect), permission scoping (what each server can access), input validation (preventing LLM-generated parameters from causing harm), and supply chain risk (malicious MCP servers in public registries). Anthropic and the MCP community have published security best practices covering authentication, authorization, and sandboxing.

Production MCP deployments should implement server allowlisting, least-privilege permissions, audit logging, and user confirmation for sensitive operations. Stdio servers inherit OS process permissions, making it critical to control which servers are installed and run.



## Key Concepts

- **Server trust model**: Allowlisting approved MCP servers; treating unverified servers as untrusted
- **Least-privilege permissions**: Each MCP server should access only the resources it needs
- **Supply chain risk**: Malicious or compromised MCP servers in public registries pose real threats
- **Stdio permission inheritance**: Local MCP servers run with the user's OS permissions
- **Input validation on servers**: MCP servers must validate tool parameters, not blindly execute LLM-generated inputs
- **User confirmation**: Requiring human approval for sensitive operations (file deletion, API writes, SQL mutations)
- **Audit logging**: Recording all tool calls, parameters, and results for security review
- **Authentication for remote servers**: OAuth 2.0, API keys, and TLS for HTTP-transport MCP servers


