---
title: Flexible Dimensions at Query Time
layout: default
---

# Flexible Dimensions at Query Time

[Home](/) · [Module 14](/14-embedding-models/) · [Matryoshka Embeddings (MRL)](/14-embedding-models/matryoshka-embeddings/) · **Flexible Dimensions at Query Time**

---

## Overview

Flexible dimensions at query time is the primary production benefit of Matryoshka Representation Learning. Instead of committing to a fixed embedding size at index time, MRL lets you choose the dimensionality per query based on latency requirements, cost constraints, or accuracy needs-without maintaining multiple indexes or re-embedding your corpus.

The workflow is straightforward: embed all documents at full dimension (e.g., 768) and store them in your vector database. At query time, embed the query at full dimension, then truncate both query and document vectors to the desired prefix length before computing similarity. Because MRL training ensures prefix dimensions are meaningful, truncated search produces valid rankings.

Common dimension tiers include 64 (ultra-fast filtering), 128–256 (standard retrieval), and full dimension (maximum accuracy). A cascading pattern works well: search at 64 dims to get top-1000 candidates, rescore at 256 dims for top-100, then rerank with a cross-encoder for final top-10. Each stage uses the same stored embeddings, just with different truncation.

This flexibility is especially valuable in multi-tenant systems where different customers have different SLA requirements, or in edge-to-cloud architectures where mobile clients use low-dimensional search while server-side processing uses full dimensions.

## Key Concepts

- **Query-time truncation**: Slice embedding vector to first k dimensions; no model re-invocation needed
- **Dimension tiers**: 64 (fast), 256 (balanced), 768+ (accurate); choose per query or pipeline stage
- **Cascading retrieval**: Low-dim first pass → higher-dim rescore → cross-encoder rerank
- **Same index, multiple speeds**: One set of stored embeddings serves all dimension tiers
- **Latency reduction**: 64-dim dot product is ~12x faster than 768-dim; meaningful for high-QPS systems
- **Storage unchanged**: Documents always stored at full dimension; truncation is compute-only at query time
- **A/B testing**: Compare retrieval quality at different dimensions on live traffic without re-indexing
- **SLA-based routing**: Route low-priority queries to low-dim search; premium queries get full-dim accuracy

