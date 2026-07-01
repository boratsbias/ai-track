---
title: Product Quantization
layout: default
---

# Product Quantization

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Vector Quantization for Scaling](/18-vector-quantization-multimodal-rag/vector-quantization-scaling/) · **Product Quantization**

---

## Overview

Product Quantization (PQ) splits each embedding vector into M sub-vectors and quantizes each sub-vector independently using a codebook of K centroids (typically K=256). Instead of storing full float32 vectors, the index stores M byte-sized codes pointing to the nearest centroid. This achieves 8–32× compression with configurable recall-quality trade-offs.

PQ is the foundation of approximate nearest neighbor (ANN) algorithms like IVF-PQ used in FAISS. The Inverted File (IVF) index clusters vectors into Voronoi cells for coarse filtering, then PQ codes enable fast approximate distance computation within each cell. The number of sub-quantizers (M) and bits per sub-quantizer control the compression-recall curve.

Product quantization is most effective for very large corpora (millions to billions of vectors) where exact search is computationally infeasible. Training the codebooks requires a representative sample of embeddings, and the IVF cluster count must be tuned for the dataset size and query latency requirements.



## Key Concepts

- **Sub-vector splitting**: Dividing a D-dimensional vector into M sub-vectors of D/M dimensions each
- **Codebook per sub-space**: K centroids (typically 256) learned via k-means on each partition
- **Byte codes**: Each sub-vector represented by one byte (index into its codebook)
- **IVF-PQ**: Inverted File index for coarse clustering combined with PQ for fast approximate distance
- **Asymmetric distance computation (ADC)**: Precomputed lookup tables for query-to-centroid distances
- **Compression-recall trade-off**: More sub-quantizers and higher K improve recall but increase storage
- **FAISS integration**: Facebook AI Similarity Search provides production-grade IVF-PQ implementations
- **Codebook training**: Requires a representative calibration set for accurate codebooks
- **nprobe parameter**: Number of IVF clusters to search; higher nprobe improves recall at higher latency


