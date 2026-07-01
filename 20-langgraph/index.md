---
title: "Module 20: LangGraph: Stateful, Multi-Agent & Human-in-the-Loop Workflows"
layout: default
---

# Module 20: LangGraph: Stateful, Multi-Agent & Human-in-the-Loop Workflows

[Home](/) · **Module 20**

---

## Overview

LangGraph extends LangChain with stateful, graph-based agent workflows. Unlike linear chains, LangGraph models agent behavior as a graph of nodes and edges with persistent state, conditional routing, human-in-the-loop interrupts, and multi-agent coordination.

LangGraph is the framework of choice for production agents that require complex control flow and state management.

## Key Concepts

- Model agent workflows as graphs with nodes, edges, and shared state
- Implement state management with typed state schemas and reducers
- Build conditional routing and dynamic edge selection based on agent decisions
- Integrate tool calling and ReAct loops within graph node functions
- Add human-in-the-loop interrupts for approval and correction workflows
- Persist graph state with checkpointing for durable, resumable agent sessions
- Design multi-agent systems with specialized subgraphs and inter-agent communication

## Sections

- [LangGraph](./langgraph/)
