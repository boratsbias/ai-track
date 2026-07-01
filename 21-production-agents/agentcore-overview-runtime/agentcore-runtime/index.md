---
title: AgentCore Runtime
layout: default
---

# AgentCore Runtime

[Home](/) · [Module 21](/21-production-agents/) · [AgentCore Overview & Runtime](/21-production-agents/agentcore-overview-runtime/) · **AgentCore Runtime**

---

## Overview

AgentCore Runtime is the execution environment where agent code runs in production. It handles request routing, session management, scaling, and integration with Bedrock models and AgentCore services (memory, gateway, identity).

You package your agent as a deployable artifact-typically a container or managed function-and AgentCore Runtime manages its lifecycle. Sessions persist across turns, and the runtime enforces timeouts, concurrency limits, and resource quotas.

Runtime integrates with AgentCore Memory for cross-session recall, AgentCore Gateway for tool routing, and AgentCore Identity for authentication. This tight integration is the main advantage over generic container hosting for agent workloads.

## Key Concepts

- Managed execution environment for agent code
- Session management across multi-turn interactions
- Auto-scaling and request routing
- Integration with Bedrock models and AgentCore services
- Deploy via containers or managed functions
- Enforces timeouts, concurrency, and resource limits
- Central hub connecting memory, gateway, and identity

