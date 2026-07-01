---
title: "Module 23: Context Engineering: Memory, Pruning & Retrieval-Augmented Context"
layout: default
---

# Module 23: Context Engineering: Memory, Pruning & Retrieval-Augmented Context

[Home](/) · **Module 23**

---

## Overview

Context engineering is the discipline of designing what information enters an LLM's context window and how it is structured. As models become capable but context remains finite, curating, compressing, and retrieving the right context determines output quality.

Context engineering subsumes prompt engineering and RAG-it is the overarching framework for feeding LLMs the right information at the right time.

## Key Concepts

- Analyze context window anatomy: system prompt, retrieved docs, tool results, conversation history
- Treat RAG as a context construction problem, not just a retrieval problem
- Design memory architectures for short-term, long-term, and episodic agent context
- Apply context compression to fit more information within finite window limits
- Implement context pruning to remove stale or irrelevant accumulated context
- Manage multi-turn conversation state and context accumulation over long sessions
- Evaluate context quality impact on LLM output accuracy and relevance

## Sections

- [Context Window Anatomy & RAG as Context Construction](./context-window-rag/)
- [Memory Architectures & Structured Context](./memory-architectures-structured-context/)
- [Context Compression, Pruning & Multi-Turn State](./context-compression-pruning/)
