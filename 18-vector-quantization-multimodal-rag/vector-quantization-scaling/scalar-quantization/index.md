---
title: Scalar Quantization
layout: default
---

# Scalar Quantization

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Vector Quantization for Scaling](/18-vector-quantization-multimodal-rag/vector-quantization-scaling/) · **Scalar Quantization**

---

## Overview

Scalar quantization compresses each dimension of a floating-point embedding vector independently into a lower-bit representation, typically mapping float32 values to int8. This reduces vector storage by 4× and enables faster distance computations using integer arithmetic, making it the simplest and most widely supported quantization method in vector databases.

The process involves computing per-dimension (or global) min/max statistics across the training set, then linearly mapping each float value to an integer range (e.g., 0–255 for 8-bit). At query time, the query vector is quantized using the same parameters, and approximate distance is computed in integer space. Residual error from quantization is typically small for well-distributed embeddings.

Scalar quantization is supported natively by most vector databases (Pinecone, Qdrant, Milvus, pgvector) and works well when embedding dimensions are roughly uniformly distributed. It pairs naturally with product quantization for further compression and is often the first quantization step before exploring more aggressive methods.



## Key Concepts

- **Per-dimension quantization**: Each embedding dimension compressed independently from float32 to int8
- **4× storage reduction**: float32 (4 bytes) to int8 (1 byte) per dimension
- **Quantization parameters**: Min/max bounds computed on a calibration set and stored with the index
- **Asymmetric distance computation**: Query vector quantized at search time using same scaling parameters
- **Recall impact**: Typically 1–3% recall degradation at 8-bit precision
- **Calibration set**: Representative sample of embeddings used to compute quantization bounds
- **Database-native support**: Built into Pinecone, Qdrant, Milvus, and pgvector
- **SIMD acceleration**: Integer dot products leverage CPU vector instructions for faster search


