---
title: AgentCore Memory
layout: default
---

# AgentCore Memory

[Home](/) · [Module 21](/21-production-agents/) · [Memory, Gateway & Identity](/21-production-agents/memory-gateway-identity/) · **AgentCore Memory**

---

## Overview

AgentCore Memory provides managed, persistent memory for agents across sessions and conversations. It stores facts, preferences, and conversation summaries that agents can retrieve in future interactions without re-deriving context from scratch.

Memory is structured into short-term (session context) and long-term (cross-session knowledge) tiers. Agents write memories via API calls during execution; retrieval is typically automatic or triggered by semantic search over stored entries.

Managed memory eliminates the need to build custom vector stores, summarization pipelines, and session stores. It integrates with AgentCore Runtime so memory reads and writes are low-latency within the agent execution path.

## Key Concepts

- Managed persistent memory across agent sessions
- Short-term session context and long-term knowledge tiers
- Semantic retrieval of relevant past memories
- Automatic summarization and memory consolidation
- API-driven read/write from agent code
- Integrated with AgentCore Runtime for low latency
- Replaces custom vector DB + session store plumbing

