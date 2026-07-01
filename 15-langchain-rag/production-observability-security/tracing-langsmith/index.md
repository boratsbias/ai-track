---
title: "Tracing & LangSmith"
layout: default
---

# Tracing & LangSmith

[Home](/) · [Module 15](/15-langchain-rag/) · [Production, Observability & Security](/15-langchain-rag/production-observability-security/) · **Tracing & LangSmith**

---

## Overview

LangSmith is LangChain's observability platform for tracing, debugging, and monitoring LLM application runs in development and production. It automatically captures the full execution tree of chains and agents: every LLM call, retrieval step, tool invocation, and parser execution with inputs, outputs, latency, and token usage.

Tracing is enabled by setting environment variables: `LANGCHAIN_TRACING_V2=true` and `LANGCHAIN_API_KEY`. Once configured, all LangChain runs are automatically sent to LangSmith without code changes. Each run appears as a nested trace tree showing the exact sequence of operations, making it easy to identify bottlenecks, errors, and unexpected behavior.

LangSmith traces are invaluable for RAG debugging: inspect which documents were retrieved, verify prompt formatting with context, check token counts against context limits, and compare outputs across model versions. The comparison view shows side-by-side traces for A/B testing different prompts, models, or retrieval configurations.

Production monitoring uses LangSmith dashboards to track error rates, latency percentiles, token consumption, and cost over time. Alerts can trigger on anomalous patterns. Feedback collection (thumbs up/down on responses) links user satisfaction data to specific traces for continuous improvement.

## Key Concepts

- **Automatic tracing**: Set LANGCHAIN_TRACING_V2=true; all runs captured without code changes
- **Trace tree**: Nested visualization of chain → retriever → LLM → parser execution hierarchy
- **Run metadata**: Inputs, outputs, latency, token counts, model name, and error details per step
- **RAG debugging**: Inspect retrieved documents, formatted prompts, and generation outputs per query
- **Comparison view**: Side-by-side traces for A/B testing prompts, models, and retrieval configs
- **Project organization**: Group traces by project for different environments (dev, staging, production)
- **Feedback collection**: Annotate traces with user feedback for quality monitoring
- **Cost tracking**: Token usage and estimated cost per run, aggregated in dashboards

