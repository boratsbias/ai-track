---
title: Agent Cards
layout: default
---

# Agent Cards

[Home](/) · [Module 21](/21-production-agents/) · [A2A (Agent-to-Agent) Protocol](/21-production-agents/a2a-protocol/) · **Agent Cards**

---

## Overview

An Agent Card is a machine-readable JSON document that describes an agent's identity, capabilities, skills, and endpoint URL. Clients fetch the card-typically from a well-known path like `/.well-known/agent.json`-before delegating work.

Cards advertise supported input/output modes, authentication requirements, and skill tags (e.g., "invoice-processing", "code-review"). This enables dynamic routing: an orchestrator can select the best agent for a subtask without maintaining a static registry.

Agent Cards are the discovery layer of A2A. They are analogous to OpenAPI specs for REST APIs or MCP server manifests, but oriented toward agent capabilities and task delegation rather than raw tool schemas.

## Key Concepts

- JSON manifest at a well-known URL path
- Describes agent name, description, and endpoint
- Lists skills/capabilities with input/output modes
- Specifies authentication and security requirements
- Enables dynamic agent selection by orchestrators
- Versioned and cacheable for runtime discovery
- Foundation for multi-agent routing without hard-coded URLs

