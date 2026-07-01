---
title: Multi-Vector Embeddings
layout: default
---

# Multi-Vector Embeddings

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Multi-Vector Embeddings**

---

## Overview

Multi-vector embeddings represent each document (and sometimes each query) with multiple vectors rather than a single aggregated vector. This approach, pioneered by ColBERT (Contextualized Late Interaction over BERT), preserves token-level granularity that single-vector models lose during pooling.

In a multi-vector model, each token in the input produces its own embedding vector. At retrieval time, the query tokens interact with all document token vectors via a "late interaction" scoring function-typically MaxSim, which sums the maximum similarity between each query token and any document token. This fine-grained matching captures partial overlaps that bi-encoders miss.

The cost is storage and compute: a 128-token document produces 128 vectors instead of one, increasing index size proportionally. ColBERTv2 mitigates this with residual compression, storing centroids plus small residual offsets. Despite higher resource requirements, multi-vector models consistently rank among the top retrievers on BEIR and MS MARCO benchmarks.

Multi-vector embeddings are best suited for high-stakes retrieval where accuracy justifies cost-legal search, scientific literature, enterprise knowledge bases-or as a reranking stage after dense first-pass retrieval.

## Key Concepts

- **Late interaction**: Query and document encoded separately; token-level similarity computed only at search time
- **MaxSim scoring**: For each query token, find max similarity to any document token; sum across query tokens
- **ColBERT architecture**: BERT encoder producing one vector per token; no pooling into single representation
- **Storage multiplier**: N tokens → N vectors per document; 128-token doc at 768 dims = 128× storage vs. bi-encoder
- **ColBERTv2 compression**: Residual vector compression reduces storage ~10x while preserving retrieval quality
- **Token-level matching**: "machine learning algorithms" matches doc containing "algorithms for ML" via partial token overlap
- **RAGate / PLAID**: Optimized indexes for efficient multi-vector search at scale
- **Bi-encoder → ColBERT pipeline**: Dense retrieval for candidate generation, ColBERT for reranking top candidates

## Subtopics

- [One Document, Many Vectors](./one-document-many-vectors/)

