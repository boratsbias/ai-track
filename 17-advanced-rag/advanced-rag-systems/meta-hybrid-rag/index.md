---
title: Meta Hybrid RAG
layout: default
---

# Meta Hybrid RAG

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Meta Hybrid RAG**

---

## Overview

Meta Hybrid RAG extends standard hybrid retrieval by adding a routing or meta-decision layer that selects which retrieval strategy-or combination of strategies-to apply for each query. Instead of always fusing dense and sparse results with fixed weights, a classifier or LLM router analyzes the query and chooses the optimal retrieval path.

This approach addresses the reality that different queries benefit from fundamentally different retrieval modes. Factual lookup queries with named entities may need sparse-heavy retrieval, analytical questions may need multi-hop graph traversal, and open-ended conceptual questions may need pure semantic search. A meta-layer can also route to specialized indexes (code, tables, FAQs) or decide to skip retrieval entirely when the LLM's parametric knowledge suffices.

Meta Hybrid RAG systems often use a lightweight classifier trained on query features (length, entity density, question type) or an LLM-based router that outputs a retrieval plan. The router's decisions become a first-class observability signal, enabling teams to audit why a particular strategy was chosen and refine routing logic over time.



## Key Concepts

- **Retrieval router**: Component that classifies queries and selects retrieval strategy before search
- **Strategy portfolio**: Collection of retrieval modes (dense, sparse, hybrid, graph, SQL, none)
- **Query classification**: Labeling queries by intent to guide routing decisions
- **Confidence-based fallback**: Escalating to heavier retrieval when initial results have low relevance
- **Multi-index routing**: Directing queries to domain-specific indexes (docs, tickets, code)
- **Retrieval abstention**: Choosing not to retrieve when query is general knowledge or out of scope
- **Router evaluation**: Measuring routing accuracy separately from end-to-end RAG quality
- **Cost-aware routing**: Balancing retrieval quality against latency and compute costs


