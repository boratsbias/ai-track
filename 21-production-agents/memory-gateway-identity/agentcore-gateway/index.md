---
title: AgentCore Gateway
layout: default
---

# AgentCore Gateway

[Home](/) · [Module 21](/21-production-agents/) · [Memory, Gateway & Identity](/21-production-agents/memory-gateway-identity/) · **AgentCore Gateway**

---

## Overview

AgentCore Gateway is a managed API gateway that routes agent tool calls to backend services, MCP servers, and AWS resources. It handles authentication, rate limiting, and protocol translation so agents interact with a unified tool interface.

Instead of embedding API keys and endpoint URLs in agent code, tools are registered in the gateway with policies. The agent calls gateway-managed tool names; the gateway resolves credentials, enforces access control, and forwards requests.

Gateway simplifies enterprise deployments where agents need access to dozens of internal APIs with different auth schemes. Centralized tool registration also enables auditing and policy enforcement at the tool boundary.

## Key Concepts

- Managed API gateway for agent tool invocations
- Routes to MCP servers, REST APIs, and AWS services
- Centralized credential management and auth translation
- Rate limiting and access policy enforcement
- Unified tool namespace for agent code
- Audit logging of all tool calls
- Eliminates hard-coded API keys in agent logic

