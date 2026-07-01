---
title: Building an A2A-Compliant Agent Server
layout: default
---

# Building an A2A-Compliant Agent Server

[Home](/) · [Module 21](/21-production-agents/) · [A2A (Agent-to-Agent) Protocol](/21-production-agents/a2a-protocol/) · **Building an A2A-Compliant Agent Server**

---

## Overview

Building an A2A-compliant server means exposing the required HTTP endpoints, publishing an Agent Card, and implementing the task state machine around your agent's core logic. The server receives a task, invokes your agent, and reports progress through task updates and artifacts.

Key implementation steps: serve `/.well-known/agent.json`, handle `tasks/send` for new work, implement status transitions, and stream or poll results. Your existing agent loop-whether ReAct, plan-and-execute, or graph-based-runs inside the task handler.

Production servers must handle concurrency (multiple simultaneous tasks), timeouts, cancellation, and authentication. Wrapping an existing agent framework (LangGraph, Strands, custom) in an A2A adapter is the typical integration pattern.

## Key Concepts

- Publish Agent Card at well-known endpoint
- Implement task creation, update, and status endpoints
- Map agent execution to task state transitions
- Emit artifacts and messages as agent progresses
- Handle input-required for human-in-the-loop flows
- Support task cancellation and timeout policies
- Authenticate clients via Bearer tokens or mTLS

