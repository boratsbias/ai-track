---
title: Quantized Embeddings
layout: default
---

# Quantized Embeddings

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Quantized Embeddings**

---

## Overview

Quantized embeddings reduce the numerical precision of vector components from float32 (32 bits per dimension) to lower-bit representations like int8 (8 bits) or uint8 (8 bits unsigned). This achieves approximately 4x storage reduction with minimal impact on retrieval quality when quantization is calibrated properly.

Quantization maps continuous embedding values to a discrete set of levels. Scalar quantization applies per-dimension min-max scaling: each dimension's float range is mapped to 0–255 (uint8) or −128–127 (int8). More advanced approaches like product quantization (PQ) and optimized scalar quantization (OSQ) further compress by grouping dimensions and sharing codebooks.

The primary motivation is cost reduction at scale. A 10-million-document index at 768 dimensions requires ~30 GB in float32 but only ~7.5 GB in int8. This directly translates to lower memory costs, faster index loading, and improved cache utilization during search. Most major vector databases (Pinecone, Qdrant, Weaviate, Milvus) support int8 quantized indexes natively.

Quantization is typically a post-processing step applied after embedding generation-no model retraining required. Calibrate quantization parameters on a sample of your embedding distribution to minimize accuracy loss.

## Key Concepts

- **Scalar quantization**: Per-dimension linear mapping from float32 range to int8/uint8 range
- **4x compression**: 8 bits vs. 32 bits per dimension; 768-dim vector: 768 bytes vs. 3072 bytes
- **Calibration**: Compute min/max (or mean/std) per dimension on a representative sample before quantizing
- **Product Quantization (PQ)**: Split vector into M subvectors, each encoded with a K-entry codebook
- **Asymmetric distance computation**: Query stays float32; document vectors quantized; approximate distance at search time
- **Recall impact**: Well-calibrated int8 quantization typically loses <2% recall@10 vs. float32
- **Native DB support**: Most vector databases accept int8 vectors and compute quantized dot products internally
- **Re-quantization**: Required when switching embedding models; store float32 originals if re-quantization flexibility needed

## Subtopics

- [Float32 → Int8 / Uint8](./float32-to-int8/)

