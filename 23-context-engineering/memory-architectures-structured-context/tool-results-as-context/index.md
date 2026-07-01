---
title: Tool Results as Context
layout: default
---

# Tool Results as Context

[Home](/) · [Module 23](/23-context-engineering/) · [Memory Architectures & Structured Context](/23-context-engineering/memory-architectures-structured-context/) · **Tool Results as Context**

---

## Overview

Tool results become part of the agent's context after each tool call-the model sees the output and decides its next action. How tool results are formatted, truncated, and stored directly impacts agent reasoning quality and context window consumption.

Large tool outputs (API responses, file contents, search results) can exhaust the context window in a single call. Strategies: summarize results before injection, store full output externally with a reference, truncate with explicit markers, or extract only relevant fields.

Tool result formatting should be consistent and parseable. Raw JSON dumps waste tokens; structured summaries with key fields highlighted help the model reason efficiently. Include metadata: tool name, timestamp, success/failure status.

## Key Concepts

- Tool outputs injected into context after each call
- Large results can exhaust the context window
- Strategies: summarize, truncate, externalize, extract fields
- Consistent formatting aids model reasoning
- Include metadata: tool name, timestamp, status
- Raw JSON dumps are token-inefficient
- Tool result management is critical for multi-step agents

