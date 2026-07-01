---
title: One Document, Many Vectors
layout: default
---

# One Document, Many Vectors

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **One Document, Many Vectors**

---

## Overview

The "one document, many vectors" paradigm fundamentally changes how retrieval scoring works. Instead of compressing an entire passage into one vector and hoping the pooling operation preserved all relevant information, multi-vector models retain per-token representations that enable fine-grained matching at search time.

Consider a query "What are the side effects of metformin?" against a medical document discussing metformin alongside other diabetes medications. A single-vector bi-encoder must encode the entire document-including unrelated drug information-into one point. The pooled vector may drift toward general "diabetes treatment" semantics, diluting the metformin-specific content. A multi-vector model keeps separate vectors for each token, allowing the query term "metformin" to strongly match the specific token occurrences regardless of surrounding context.

This approach is especially powerful for long documents where a single vector cannot represent all topics equally. Each segment's tokens maintain distinct representations, and the MaxSim operator naturally focuses on the most relevant passage within a long document.

The engineering challenge is index size and query latency. Storing hundreds of vectors per document and computing token-level interactions at query time requires specialized indexes (PLAID, RAGatouille) and GPU acceleration for interactive search speeds.

## Key Concepts

- **Per-token encoding**: Each input token gets its own embedding vector from the transformer encoder
- **No information bottleneck**: Pooling into one vector is eliminated; all token-level information preserved
- **MaxSim operator**: score(q,d) = Σᵢ max_j(cos(qᵢ, d_j)) - sum of best matches per query token
- **Long document handling**: Relevant passage within a long doc matched without chunking artifacts
- **Index size scaling**: Storage grows with document length; compression techniques (residual PQ) are essential
- **Query encoding**: Queries also produce multiple vectors (typically fewer tokens than documents)
- **PLAID indexing**: Clustering-based index partitioning multi-vector documents for sub-linear search
- **Interaction vs. representation**: Encoding is cheap (same as bi-encoder); scoring is expensive (token-level comparison)

