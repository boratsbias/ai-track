---
title: Query Transformations
layout: default
---

# Query Transformations

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Query Transformations**

---

## Overview

Query transformations rewrite, expand, or decompose user queries before retrieval to improve recall and precision. Raw user queries are often ambiguous, overly broad, or missing context from prior conversation turns. Transformation techniques bridge the gap between how users ask questions and how documents are indexed.

Common transformations include query expansion (generating synonyms or related terms), HyDE (Hypothetical Document Embeddings, where an LLM generates a hypothetical answer and its embedding is used for search), step-back prompting (abstracting to a broader question first), and sub-query decomposition (breaking complex multi-part questions into independent retrievable units). Multi-query retrieval runs several transformed versions in parallel and merges results.

These techniques are especially valuable in conversational RAG where follow-up questions like "What about the pricing?" lack standalone meaning. Query transformation can inject conversation history, resolve pronouns, and produce self-contained search queries. The trade-off is added latency and LLM cost per retrieval call, so transformations are often applied selectively based on query complexity signals.



## Key Concepts

- **Query expansion**: Adding synonyms, acronyms, or related terms to broaden recall
- **HyDE**: Generating a fake answer passage and using its embedding for retrieval
- **Sub-query decomposition**: Splitting compound questions into independent retrieval queries
- **Step-back prompting**: Asking a broader conceptual question first for background context
- **Conversational query rewriting**: Using chat history to resolve pronouns into standalone queries
- **Multi-query retrieval**: Running multiple transformed queries in parallel and deduplicating results
- **Query routing via transformation**: Using the transformation step to classify query type
- **Transformation cost control**: Caching rewritten queries or applying transforms only on low-confidence retrievals


