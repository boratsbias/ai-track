---
title: Maximum Compression
layout: default
---

# Maximum Compression

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Maximum Compression**

---

## Overview

Maximum compression in embedding systems refers to reducing vector storage to the theoretical minimum while maintaining usable retrieval quality. Binary embeddings represent the extreme end of this spectrum-one bit per dimension-achieving up to 32x compression over float32 representations. For a corpus of 100 million documents at 768 dimensions, binary storage requires ~7.2 GB versus ~230 GB for float32.

Beyond simple sign-based binarization, advanced techniques include product quantization (PQ), scalar quantization to int8/uint8, and two-stage pipelines where compressed vectors serve as a coarse filter. The Residual Quantization (RQ) approach stores a binary approximation plus a small residual correction vector for rescoring.

Maximum compression is justified when storage cost dominates the system budget-edge deployment, mobile search, or billion-document indexes where even int8 quantization is insufficient. The key engineering decision is determining acceptable recall loss: benchmark binary retrieval recall@k against your float baseline on representative queries before committing to maximum compression.

Modern vector databases support mixed-precision indexes where documents are stored in binary format but rescored with float vectors for top candidates, giving the best of both compression and accuracy.

## Key Concepts

- **1 bit per dimension**: Theoretical minimum for per-dimension encoding; 768 dims = 96 bytes per vector
- **Product Quantization (PQ)**: Split vector into subvectors, each quantized to a codebook entry; further compression beyond binary
- **Two-stage retrieval**: Binary index returns top-1000 candidates; float reranker scores top-100 for final results
- **Storage math**: 1B documents × 768 dims × 1 bit = ~96 GB (vs. ~3 TB float32)
- **SIMD acceleration**: Hamming distance benefits from AVX-512 popcount instructions on modern CPUs
- **Rescoring overhead**: Additional float computation on candidates adds latency but restores precision
- **Index rebuild**: Binary codes must be regenerated when the embedding model changes
- **Quality threshold**: Accept binary compression when recall@10 loss is <10% on domain-specific benchmarks

