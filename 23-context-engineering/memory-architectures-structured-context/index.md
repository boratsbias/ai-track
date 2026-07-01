---
title: Memory Architectures & Structured Context
layout: default
---

# Memory Architectures & Structured Context

[Home](/) · [Module 23](/23-context-engineering/) · [Memory Architectures & Structured Context](/23-context-engineering/memory-architectures-structured-context/)

---

## Overview

Agents accumulate context from conversations, tool results, and structured data sources. Memory architectures define how this information is stored, retrieved, and injected back into the context window over time.

Effective memory separates agents that forget everything after each turn from agents that learn and adapt across sessions.

## Key Concepts

- Compare memory architectures: buffer, summary, vector store, and knowledge graph memory
- Integrate tool execution results into agent context for multi-step reasoning
- Format structured data (JSON, tables, API responses) for optimal LLM comprehension
- Design context injection strategies for different memory types and retrieval triggers
- Manage memory growth and eviction policies for long-running agent sessions
- Evaluate memory architecture impact on agent task completion and coherence

## Topics

- [Memory Architectures](./memory-architectures/)
- [Tool Results as Context](./tool-results-as-context/)
- [Structured Data as Context](./structured-data-as-context/)
