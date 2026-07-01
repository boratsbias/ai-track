---
title: A2A Architecture
layout: default
---

# A2A Architecture

[Home](/) · [Module 21](/21-production-agents/) · [A2A (Agent-to-Agent) Protocol](/21-production-agents/a2a-protocol/) · **A2A Architecture**

---

## Overview

A2A architecture follows a client-server model where one agent acts as a client delegating a task and another acts as a server executing it. Communication happens over HTTP with JSON payloads, using RESTful endpoints for task submission, status polling, and result retrieval.

The architecture separates discovery (via Agent Cards), transport (HTTP + optional streaming), and task semantics (task states, artifacts, messages). This layering lets implementers swap transport details while keeping task lifecycle behavior consistent across ecosystems.

Servers expose a well-known endpoint structure; clients resolve an agent's capabilities from its Agent Card before submitting work. Multi-turn interactions are modeled as task updates and message exchanges rather than stateless request-response cycles.

## Key Concepts

- Client-server model: delegating agent vs. executing agent
- HTTP-based transport with JSON task payloads
- Agent Cards for discovery and capability advertisement
- Task lifecycle: submitted → working → completed/failed
- Artifact and message exchange within a task
- Optional streaming for incremental results
- Layered design: discovery, transport, task semantics

