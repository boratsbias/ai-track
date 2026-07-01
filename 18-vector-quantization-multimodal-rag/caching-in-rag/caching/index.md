---
title: Caching
layout: default
---

# Caching

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Caching in RAG](/18-vector-quantization-multimodal-rag/caching-in-rag/) · **Caching**

---

## Overview

Caching in RAG systems stores and reuses previously computed results to reduce latency, cost, and redundant computation across repeated or similar queries. RAG pipelines involve multiple expensive steps-embedding, retrieval, reranking, and LLM generation-each of which can be cached independently or as part of an end-to-end response cache.

Response-level caching stores complete RAG answers keyed by query hash, returning cached responses for identical queries. Component-level caching stores intermediate results: query embeddings, retrieved document sets, reranker scores, and LLM completions. Invalidation strategies must account for knowledge base updates, model changes, and TTL expiration.

Effective caching can reduce RAG latency by 50–90% for repeated queries and cut LLM costs significantly in production workloads with query overlap. The challenge is maintaining cache freshness when underlying documents change and handling the long tail of unique queries that never hit cache.



## Key Concepts

- **Response caching**: Storing complete RAG answers keyed by normalized query text
- **Component-level caching**: Caching intermediate results (embeddings, retrieval sets, reranker scores)
- **Cache invalidation**: Strategies for expiring stale entries when documents or models change
- **TTL-based expiration**: Time-to-live policies balancing freshness against cache hit rates
- **Embedding cache**: Storing query embeddings to skip re-computation on repeated queries
- **Retrieval cache**: Caching document sets for identical queries to skip vector database lookups
- **LLM completion cache**: Reusing generated responses for identical query-context pairs
- **Cache hit rate optimization**: Query normalization and fuzzy matching to maximize reuse


