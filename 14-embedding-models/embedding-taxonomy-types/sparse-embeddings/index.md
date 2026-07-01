---
title: Sparse Embeddings
layout: default
---

# Sparse Embeddings

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Sparse Embeddings**

---

## Overview

Sparse embeddings produce high-dimensional vectors where the vast majority of values are zero, resembling traditional bag-of-words or TF-IDF representations but learned rather than hand-crafted. Each non-zero dimension corresponds to a vocabulary term or learned lexical feature, with the weight indicating term importance for that document.

Unlike dense embeddings that compress meaning into a few hundred dimensions, sparse vectors can have tens or hundreds of thousands of dimensions-but only a small fraction are active per document. This sparsity enables efficient inverted-index storage and search, the same infrastructure used by BM25 and Elasticsearch for decades.

Learned sparse models like SPLADE (Sparse Lexical and Expansion Model) combine the efficiency of lexical matching with neural learning. SPLADE uses a BERT-based encoder with sparse regularization to produce weighted term expansions-"car" might also activate "automobile" and "vehicle" with lower weights. This captures both exact matches and learned synonymy.

Sparse embeddings are particularly valuable in hybrid retrieval pipelines where they complement dense semantic search. They preserve exact keyword matching that dense models sometimes miss and provide interpretable activation patterns.

## Key Concepts

- **Sparsity**: Typically >99% of vector dimensions are zero; only active dimensions are stored
- **Inverted index**: Search structure mapping each term to documents containing it; enables fast lexical retrieval
- **SPLADE**: Learned sparse model using log-saturation and FLOPS regularization for controllable sparsity
- **Term expansion**: Sparse models learn to activate related terms not literally present in the input text
- **BM25 as sparse baseline**: Traditional probabilistic sparse retrieval; strong benchmark for learned sparse models
- **Storage efficiency**: Store only (dimension_id, weight) pairs for non-zero entries
- **Hybrid with dense**: Combine sparse and dense scores via weighted sum or reciprocal rank fusion
- **Interpretability**: Non-zero dimensions map to human-readable terms, aiding debugging and explainability

## Subtopics

- [Lexical Signals Preserved](./sparse-lexical-signals/)

