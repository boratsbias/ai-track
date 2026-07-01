---
title: Memory Architectures
layout: default
---

# Memory Architectures

[Home](/) · [Module 23](/23-context-engineering/) · [Memory Architectures & Structured Context](/23-context-engineering/memory-architectures-structured-context/) · **Memory Architectures**

---

## Overview

Memory architectures define how agents store and retrieve information across conversation turns and sessions. Unlike the fixed context window, memory systems persist beyond a single request-enabling personalization, learning, and long-horizon tasks.

Common tiers: working memory (current conversation in context window), short-term memory (recent session summaries), long-term memory (persistent facts and preferences in vector stores or databases), and episodic memory (specific past interaction records).

Design choices: what to remember, when to write, how to retrieve, and when to forget. Unbounded memory growth degrades retrieval quality; consolidation and summarization keep memory stores manageable and relevant.

## Key Concepts

- Working memory: current conversation in context window
- Short-term: recent session summaries and state
- Long-term: persistent facts/preferences in vector DB
- Episodic: records of specific past interactions
- Write policy: what to remember and when
- Retrieval policy: semantic search, recency, relevance
- Consolidation and forgetting prevent unbounded growth

