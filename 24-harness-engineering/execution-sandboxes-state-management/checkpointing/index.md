---
title: Checkpointing
layout: default
---

# Checkpointing

[Home](/) · [Module 24](/24-harness-engineering/) · [Execution Sandboxes, State Management & Agent Harness Patterns](/24-harness-engineering/execution-sandboxes-state-management/) · **Checkpointing**

---

## Overview

Checkpointing saves agent state at defined points so execution can resume from that point later-after failures, for human review, or across sessions. A checkpoint is a serializable snapshot of the full agent state at a specific step.

In harness engineering, checkpointing enables: pause-and-inspect during eval runs, resume from mid-trajectory states, fork execution to test alternative paths, and regression testing against saved checkpoints.

Implementation: define what constitutes state, serialize at checkpoint boundaries, store in a checkpointer backend (memory, SQLite, Postgres), and load state to resume. LangGraph's checkpointer API is a reference implementation.

## Key Concepts

- Serializable snapshot of agent state at a point in time
- Resume execution after failures or interruptions
- Pause-and-inspect during eval runs
- Fork execution to test alternative paths
- Regression testing against saved checkpoints
- Checkpointer backends: memory, SQLite, Postgres
- LangGraph checkpointer as reference implementation

