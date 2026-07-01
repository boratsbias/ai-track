---
title: LangGraph
layout: default
---

# LangGraph

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/)

---

## Overview

LangGraph provides the core abstractions for building stateful agent graphs: StateGraph for defining workflow topology, nodes for computation steps, edges for routing, and checkpointers for persistence.

This section covers the full LangGraph API from foundations through multi-agent orchestration and production deployment.

## Key Concepts

- Set up LangGraph projects and understand core graph concepts
- Define typed state schemas with Annotated reducers for state updates
- Implement nodes as Python functions that read and update graph state
- Configure edges and conditional routing for dynamic workflow control
- Build ReAct-style tool-calling agents within graph nodes
- Add human-in-the-loop with interrupt nodes and resume commands
- Deploy LangGraph agents with persistence, streaming, and observability

## Topics

- [LangGraph Foundations & Setup](./langgraph-foundations/)
- [Core Graph Concepts](./core-graph-concepts/)
- [State Management](./state-management/)
- [Nodes](./nodes/)
- [Edges & Routing](./edges-routing/)
- [Tool-Calling & ReACT](./tool-calling-react/)
- [Human-in-the-Loop](./human-in-the-loop/)
- [Memory & Persistence](./memory-persistence/)
- [Multi-Agent Systems](./multi-agent-systems/)
- [Streaming & Observability](./streaming-observability/)
- [LangGraph Platform](./langgraph-platform/)
