---
title: Binary Embeddings
layout: default
---

# Binary Embeddings

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Binary Embeddings**

---

## Overview

Binary embeddings compress dense vectors into bit strings where each dimension is reduced to a single bit (0 or 1), typically by thresholding at zero after an optional rotation or transformation. This achieves maximum compression-768 float32 dimensions become 96 bytes-and enables extremely fast search using Hamming distance (XOR + popcount) instead of floating-point operations.

The tradeoff is accuracy: binarization discards magnitude information and increases collision rates in embedding space. However, research shows that with proper training (BinaryBERT, binarized sentence-transformers) or post-hoc binarization with learned thresholds, binary embeddings retain 85–95% of full-precision retrieval recall on many benchmarks.

Binary embeddings shine in resource-constrained scenarios: mobile on-device search, embedded systems, and billion-scale corpora where float32 storage is prohibitive. Hamming distance computation is SIMD-friendly and requires no floating-point hardware. Some vector databases (Qdrant, Milvus) natively support binary indexes.

Binary embeddings are often used as a first-stage retriever in multi-stage pipelines: binary search narrows millions of candidates to thousands, then a full-precision reranker or cross-encoder produces the final ranking.

## Key Concepts

- **Binarization**: Convert float dimensions to bits via sign function: bit = 1 if value ≥ 0, else 0
- **Hamming distance**: Count of differing bits between two binary vectors; computed efficiently with XOR and popcount
- **32x compression**: 768 float32 dims (3072 bytes) → 768 bits (96 bytes)
- **Locality Sensitive Hashing (LSH)**: Binary embeddings naturally support LSH for sub-linear approximate search
- **Rescoring pipeline**: Binary retrieval for candidate generation, float reranking for precision
- **Asymmetric distance computation (ADC)**: Precompute binary document codes; compute approximate distance to query at search time
- **Training-aware binarization**: Models trained with binary constraints outperform post-hoc thresholding of float models
- **Recall degradation**: Expect 5–15% recall@10 drop vs. float32; acceptable for first-stage filtering

## Subtopics

- [Maximum Compression](./maximum-compression/)

