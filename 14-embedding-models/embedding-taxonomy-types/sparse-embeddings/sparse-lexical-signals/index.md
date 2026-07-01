---
title: Lexical Signals Preserved
layout: default
---

# Lexical Signals Preserved

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Lexical Signals Preserved**

---

## Overview

Lexical signals-the presence and frequency of specific words and phrases-remain critical for retrieval accuracy even in the age of dense semantic embeddings. Dense models can fail on queries requiring exact term matches: product SKUs, legal citations, medical codes, person names, and technical identifiers that have no semantic paraphrase.

Sparse embeddings explicitly preserve lexical signals by maintaining a direct mapping between vector dimensions and vocabulary terms. When a query contains "Section 404 compliance," a sparse retriever activates the exact term "404" and related learned expansions, ensuring documents containing that specific phrase rank highly.

Learned sparse models improve on traditional TF-IDF by learning which term expansions are relevant. SPLADE's sparse regularization encourages the model to activate a controlled number of terms, balancing recall (activating related terms) against precision (not over-expanding to irrelevant terms). The FLOPS (Frequency-weighted Log Odds Product of Sparsity) penalty directly controls average sparsity at training time.

In production RAG, preserving lexical signals through sparse retrieval prevents the "semantic drift" problem where dense retrievers return topically related but factually wrong documents. Hybrid pipelines that fuse sparse and dense scores consistently outperform either approach alone on diverse query types.

## Key Concepts

- **Exact match retrieval**: Sparse methods guarantee documents containing query terms receive non-zero scores
- **Term weighting**: Learned weights (not just TF-IDF) reflect term importance in context
- **Query expansion**: Sparse models expand queries to related terms without manual synonym dictionaries
- **Semantic drift**: Dense-only retrieval may return topically similar but factually incorrect documents
- **SKU and identifier search**: Product codes, error codes, and UUIDs require lexical matching
- **FLOPS regularization**: Training penalty controlling average number of active dimensions per document
- **Elasticsearch compatibility**: Learned sparse vectors can be indexed in sparse vector fields alongside dense vectors
- **Reciprocal Rank Fusion**: Combines ranked lists from sparse and dense retrievers without score calibration

