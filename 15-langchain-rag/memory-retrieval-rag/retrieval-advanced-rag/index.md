---
title: "Retrieval & Advanced RAG"
layout: default
---

# Retrieval & Advanced RAG

[Home](/) · [Module 15](/15-langchain-rag/) · [Memory, Retrieval & RAG](/15-langchain-rag/memory-retrieval-rag/) · **Retrieval & Advanced RAG**

---

## Overview

Beyond basic vector similarity search, LangChain supports advanced retrieval patterns that significantly improve RAG accuracy. These patterns address common failure modes: irrelevant chunks retrieved due to semantic drift, insufficient context from single-pass retrieval, and queries that don't match document vocabulary.

Multi-query retrieval uses an LLM to generate multiple reformulations of the user's question, retrieves documents for each variant, and deduplicates results. This captures different phrasings and angles of the same information need. `MultiQueryRetriever` automates this pattern. Parent-document retrieval embeds small chunks for precise matching but returns larger parent documents for context, balancing retrieval precision with generation context.

Ensemble retrieval combines multiple retrievers-e.g., vector search and BM25 keyword search-using weighted score fusion or reciprocal rank fusion (RRF). `EnsembleRetriever` runs both in parallel and merges results. Contextual compression retrieves broadly then uses an LLM to extract only relevant portions from each document, reducing noise in the generation context.

These advanced patterns compose with LCEL: a retriever feeds into a document chain, and the full pipeline supports streaming and async. Each pattern adds latency and cost (additional LLM calls) that must be justified by measurable retrieval quality improvements on domain-specific benchmarks.

## Key Concepts

- **MultiQueryRetriever**: LLM generates query variants; retrieves for each; deduplicates merged results
- **ParentDocumentRetriever**: Small child chunks for search; returns parent documents for LLM context
- **EnsembleRetriever**: Combines multiple retrievers (vector + BM25) with weighted or RRF fusion
- **ContextualCompressionRetriever**: Retrieves broadly; LLM extracts relevant sentences from each document
- **Self-query retriever**: LLM parses natural language query into structured metadata filters + semantic query
- **Time-weighted retriever**: Decays scores for older documents; prioritizes recent content
- **Reciprocal Rank Fusion (RRF)**: Combines ranked lists without score normalization: score = Σ 1/(k + rank)
- **Latency tradeoff**: Advanced patterns add 1–3 LLM calls per query; benchmark quality gain vs. cost increase

