---
title: LangGraph Persistence
layout: default
---

# LangGraph Persistence

[Home](/) · [Module 24](/24-harness-engineering/) · [Execution Sandboxes, State Management & Agent Harness Patterns](/24-harness-engineering/execution-sandboxes-state-management/) · **LangGraph Persistence**

---

## Overview

LangGraph persistence stores graph state-node outputs, channel values, and metadata-across invocations using checkpointers. This enables multi-turn conversations, human-in-the-loop interrupts, and crash recovery for graph-based agents.

Persistence backends range from in-memory (development) to SQLite (single-node) to Postgres (production). Each graph invocation reads the latest checkpoint, executes new nodes, and writes an updated checkpoint.

In harness engineering, LangGraph persistence lets you: replay graph execution from any checkpoint, inject states for testing specific nodes, and verify state transitions match expectations at each step.

## Key Concepts

- Stores graph state across invocations via checkpointers
- Enables multi-turn, interrupts, and crash recovery
- Backends: in-memory, SQLite, Postgres
- Read checkpoint → execute nodes → write checkpoint
- Replay execution from any saved checkpoint
- Inject states for targeted node testing
- Verify state transitions at each step in evals

