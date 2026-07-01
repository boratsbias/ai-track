---
title: Foundations of RAG
layout: default
---

# Foundations of RAG

[Home](/) · [Module 16](/16-foundations-of-rag/) · [Foundations of RAG](/16-foundations-of-rag/foundations-of-rag/)

---

## Overview

Vanilla RAG connects a retriever to an LLM generator: relevant documents are fetched at query time and injected into the prompt as context. This section covers each pipeline component and retrieval method in depth.

Mastering vanilla RAG before advanced variants prevents over-engineering and establishes retrieval quality baselines.

## Key Concepts

- Implement the vanilla RAG pipeline end-to-end: ingest through generation
- Configure embedding models and evaluate retrieval quality on domain queries
- Apply chunking strategies: fixed-size, semantic, recursive, and document-structure-aware
- Implement BM25 sparse retrieval and understand its lexical matching strengths
- Apply SPLADE for learned sparse representations with lexical grounding
- Use ColBERT multi-vector retrieval for fine-grained token-level matching
- Diagnose RAG failures: retrieval misses vs generation hallucination vs chunking issues

## Topics

- [Vanilla RAG](./vanilla-rag/)
- [Embedding Models](./embedding-models-rag/)
- [Chunking Strategies](./chunking-strategies/)
- [BM25](./bm25/)
- [SPLADE](./splade/)
- [Multi Vector COLBERT](./multi-vector-colbert/)
