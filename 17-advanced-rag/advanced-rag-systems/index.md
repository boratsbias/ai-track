---
title: Advanced RAG Systems
layout: default
---

# Advanced RAG Systems

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/)

---

## Overview

Advanced RAG systems add intelligence to each pipeline stage: smarter queries, better retrieval fusion, reranking, self-evaluation, and adaptive routing. This section covers the major advanced patterns with implementation guidance.

Each technique addresses a specific failure mode-knowing when to apply which pattern is the core engineering skill.

## Key Concepts

- Build hybrid RAG with reciprocal rank fusion across dense and sparse retrievers
- Implement meta hybrid RAG with learned retrieval strategy selection
- Apply query transformations to bridge vocabulary mismatch between queries and documents
- Integrate cross-encoder rerankers for precision-focused retrieval refinement
- Build self-RAG with retrieval and generation self-evaluation loops
- Implement corrective RAG with confidence-based retrieval fallback to web search
- Design adaptive RAG pipelines that route queries to optimal retrieval strategies

## Topics

- [Hybrid RAG](./hybrid-rag/)
- [Meta Hybrid RAG](./meta-hybrid-rag/)
- [Query Transformations](./query-transformations/)
- [RAG Evaluations](./rag-evaluations/)
- [Rerankers](./rerankers/)
- [Self RAG](./self-rag/)
- [Corrective RAG](./corrective-rag/)
- [Adaptive RAG](./adaptive-rag/)
- [Contextual Retrieval](./contextual-retrieval/)
- [Agentic RAG](./agentic-rag/)
