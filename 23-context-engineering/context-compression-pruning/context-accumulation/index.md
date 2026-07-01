---
title: Context Accumulation
layout: default
---

# Context Accumulation

[Home](/) · [Module 23](/23-context-engineering/) · [Context Compression, Pruning & Multi-Turn State](/23-context-engineering/context-compression-pruning/) · **Context Accumulation**

---

## Overview

Context accumulation is the gradual growth of context over a multi-step agent run-each tool call, retrieval, and reasoning step adds tokens. Without management, agents hit context limits mid-task and fail or degrade silently.

Accumulation sources: conversation messages, tool results, retrieved documents, intermediate reasoning, and system prompt overhead. In a 10-step agent loop with large tool outputs, context can grow 10x the initial prompt size.

Mitigation strategies: rolling window (keep last N steps), progressive summarization (compress older steps), external memory (store details outside window, keep references), and selective re-retrieval (fetch details only when needed). Plan for accumulation in agent architecture from the start.

## Key Concepts

- Context grows with each tool call, retrieval, and reasoning step
- 10-step agent loop can 10x initial prompt size
- Sources: messages, tool results, docs, reasoning traces
- Hitting limits mid-task causes silent degradation or failure
- Rolling window: keep last N steps in context
- Progressive summarization of older steps
- Plan accumulation mitigation in agent architecture upfront

