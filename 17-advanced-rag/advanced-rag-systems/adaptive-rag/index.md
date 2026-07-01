---
title: Adaptive RAG
layout: default
---

# Adaptive RAG

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Adaptive RAG**

---

## Overview

Adaptive RAG dynamically selects the retrieval strategy based on query complexity and type, rather than applying a one-size-fits-all pipeline to every question. Research shows that simple factual queries waste compute on multi-step retrieval, while complex multi-hop questions fail with single-pass retrieval. Adaptive RAG uses a router to match query characteristics with the appropriate retrieval depth.

The routing classifier categorizes queries into tiers: no retrieval (answer from LLM knowledge), single-step retrieval (standard vector search), and multi-step retrieval (iterative or agentic search). This classification can be learned from labeled data or implemented with an LLM-based router that analyzes query features like entity count, question complexity, and required reasoning steps.

Adaptive RAG optimizes the cost-quality trade-off across a query distribution. Simple questions get fast, cheap answers while complex questions receive the full retrieval budget they need. Monitoring router decisions and downstream answer quality helps teams calibrate routing thresholds and expand strategy coverage over time.



## Key Concepts

- **Query complexity classifier**: Model categorizing queries by required retrieval depth
- **Retrieval abstention**: Skipping retrieval when LLM parametric knowledge is sufficient
- **Single-step retrieval**: Standard one-pass vector or hybrid search for factual queries
- **Multi-step retrieval**: Iterative retrieval with intermediate reasoning for multi-hop questions
- **Cost-quality optimization**: Allocating retrieval compute proportional to query difficulty
- **Router training data**: Labeled examples of query complexity tiers for supervised training
- **LLM-based routing**: Lightweight LLM call to classify query type and select strategy
- **Strategy escalation**: Starting with cheap retrieval and escalating if results are insufficient
- **Latency profiling**: Measuring per-strategy latency to set SLA-aware routing thresholds


