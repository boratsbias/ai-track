---
title: Context Compression
layout: default
---

# Context Compression

[Home](/) · [Module 23](/23-context-engineering/) · [Context Compression, Pruning & Multi-Turn State](/23-context-engineering/context-compression-pruning/) · **Context Compression**

---

## Overview

Context compression reduces the token footprint of conversation history, retrieved documents, or tool results while preserving information essential for the current task. It is necessary when interactions exceed context window limits.

Techniques include: summarization (LLM-generated summaries of older turns), extraction (keep only key facts and decisions), embedding-based selection (retrieve most relevant past context), and token-level compression methods.

Compression is lossy-poorly compressed context loses details the model needs for the current turn. Validate compression quality by comparing agent performance with full vs. compressed context on evaluation tasks.

## Key Concepts

- Reduces token footprint while preserving key information
- Summarization of older conversation turns
- Extraction: keep key facts, decisions, and action items
- Embedding-based selection of relevant past context
- Lossy process-validate against full-context baseline
- Required when interactions exceed window limits
- Balance compression ratio against information retention

