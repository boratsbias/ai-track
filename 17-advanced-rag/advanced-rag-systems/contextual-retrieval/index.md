---
title: Contextual Retrieval
layout: default
---

# Contextual Retrieval

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Contextual Retrieval**

---

## Overview

Contextual Retrieval, pioneered by Anthropic, addresses a fundamental chunking problem: isolated text chunks lose the surrounding document context that makes them meaningful. A chunk reading "Revenue grew 15% year-over-year" is useless without knowing it refers to Q3 2024 EMEA results from Acme Corp's annual report. Contextual retrieval prepends situating context to each chunk before embedding.

During indexing, an LLM generates a short contextual description for each chunk based on the full source document. For example, "This chunk is from Acme Corp's 2024 annual report, EMEA region, discussing Q3 revenue performance." This context prefix is concatenated with the chunk text before embedding, dramatically improving retrieval accuracy for ambiguous chunks.

Anthropic reported up to 49% reduction in failed retrievals when combining contextual embeddings with contextual BM25. The approach adds indexing cost (one LLM call per chunk) but requires no changes to the retrieval or generation pipeline. Contextual retrieval is most impactful for documents with repetitive structure (legal contracts, financial reports, technical manuals) where chunks look similar in isolation.



## Key Concepts

- **Context prepending**: LLM-generated situating text added to each chunk before embedding
- **Chunk isolation problem**: Standard chunking strips document-level context that disambiguates passages
- **Contextual embeddings**: Embedding the chunk together with its generated context prefix
- **Contextual BM25**: Applying the same context prefix to sparse indexes for hybrid retrieval gains
- **Indexing cost**: One LLM call per chunk during index build, amortized over many queries
- **Prompt caching optimization**: Caching the full document and generating context for all chunks in one session
- **Combined with reranking**: Contextual retrieval improves first-stage recall; reranking boosts precision
- **High-impact document types**: Structured reports, legal documents, and manuals where chunks lack standalone meaning


