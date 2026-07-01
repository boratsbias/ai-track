---
title: "Memory & Persistence"
layout: default
---

# Memory & Persistence

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Memory & Persistence**

---

## Overview

Memory and persistence in LangGraph enable agents to maintain state across conversation turns and resume interrupted workflows. Checkpointing saves the complete graph state after each node execution to a checkpointer backend. When a graph is invoked with the same thread_id, it loads the latest checkpoint and continues from where it left off.

LangGraph provides several checkpointer implementations: MemorySaver (in-memory, for development), SqliteSaver (SQLite database, for single-server production), and PostgresSaver (PostgreSQL, for multi-server production). Checkpoints store the full state, metadata (node name, step number, timestamp), and parent checkpoint references for history traversal.

Persistence enables multi-turn conversations (the agent remembers prior turns), crash recovery (resume after server restart), human-in-the-loop (pause and resume across sessions), and time-travel debugging (replay from any prior checkpoint). Thread IDs identify conversation sessions; configurable thread_id in RunnableConfig scopes persistence.



## Key Concepts

- **Checkpointer**: Backend storing graph state snapshots after each node execution
- **MemorySaver**: In-memory checkpointer for development and testing
- **SqliteSaver / PostgresSaver**: Persistent checkpointers for production deployments
- **thread_id**: Configuration parameter scoping checkpoints to a conversation session
- **Multi-turn conversations**: Loading prior checkpoint state enables agents to remember previous turns
- **Crash recovery**: Resuming from the last checkpoint after server restart or failure
- **Checkpoint history**: Traversing prior checkpoints for debugging and time-travel replay
- **State serialization**: Checkpointers serialize TypedDict/Pydantic state to storable format


