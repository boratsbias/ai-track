---
title: Multi-Turn Conversation State
layout: default
---

# Multi-Turn Conversation State

[Home](/) · [Module 23](/23-context-engineering/) · [Context Compression, Pruning & Multi-Turn State](/23-context-engineering/context-compression-pruning/) · **Multi-Turn Conversation State**

---

## Overview

Multi-turn conversation state tracks what has happened across turns-user goals, decisions made, tool results accumulated, and pending actions. Without explicit state management, the model relies entirely on raw message history, which grows unboundedly.

State can be implicit (message list grows each turn) or explicit (structured state object updated each turn). Explicit state-stored as JSON, a graph checkpoint, or session record-enables compression, pruning, and resumption after interruptions.

Production agents maintain state outside the context window: databases, checkpointers, or session stores. Each turn reconstructs context from state + recent history rather than replaying the entire conversation verbatim.

## Key Concepts

- Tracks goals, decisions, and accumulated results across turns
- Implicit state: growing message list (unbounded)
- Explicit state: structured object updated each turn
- Enables compression, pruning, and session resumption
- State stored in DB, checkpointer, or session store
- Each turn reconstructs context from state + recent history
- Foundation for long-running agent conversations

