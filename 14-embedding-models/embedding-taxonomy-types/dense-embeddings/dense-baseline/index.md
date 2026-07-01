---
title: The Baseline
layout: default
---

# The Baseline

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **The Baseline**

---

## Overview

The dense embedding baseline refers to the standard approach of encoding text into a single L2-normalized float32 vector using a pretrained bi-encoder model, then retrieving via approximate nearest neighbor search. This pattern-embed documents offline, embed queries at runtime, rank by cosine similarity-underpins the majority of production RAG and semantic search systems.

Baseline dense retrieval typically uses models in the 768–1024 dimension range trained on large-scale contrastive datasets (MS MARCO, NLI, synthetic pairs). Models like `BAAI/bge-base-en-v1.5`, `intfloat/e5-base-v2`, and `sentence-transformers/all-mpnet-base-v2` represent strong starting points with well-documented performance on MTEB retrieval tasks.

The baseline establishes performance and cost metrics against which compression techniques are measured. A float32 vector of dimension 768 requires 3 KB per document; at 10 million documents, that's ~30 GB of vector storage alone. Quantization, binary encoding, and Matryoshka truncation each offer paths to reduce this footprint while maintaining acceptable recall.

Before adopting advanced embedding types, benchmark your dense baseline on domain-specific queries. Many applications find a well-chosen dense model with hybrid BM25 fusion sufficient, making further compression unnecessary.

## Key Concepts

- **Bi-encoder retrieval**: Query and document encoded independently; similarity computed post-hoc via vector distance
- **Float32 storage**: Full-precision vectors; 4 bytes per dimension (3 KB for 768-dim embeddings)
- **Cosine similarity via dot product**: After L2 normalization, argmax dot product equals argmax cosine similarity
- **Top-k retrieval**: Return the k nearest neighbors; typical values are k=5–20 for RAG, k=100 before reranking
- **Embedding model selection**: Match model to domain (general, code, multilingual) and benchmark on your query set
- **Index rebuild cost**: Changing embedding models requires re-embedding the entire corpus
- **Recall@k**: Fraction of relevant documents found in top-k results; primary metric for retriever evaluation
- **Latency profile**: Embedding inference (~10–50ms) + ANN search (~1–10ms) dominates query time

