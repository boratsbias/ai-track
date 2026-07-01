---
title: Binary Quantization
layout: default
---

# Binary Quantization

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Vector Quantization for Scaling](/18-vector-quantization-multimodal-rag/vector-quantization-scaling/) · **Binary Quantization**

---

## Overview

Binary quantization reduces each embedding dimension to a single bit (0 or 1), achieving up to 32× compression compared to float32. Each dimension is thresholded against a learned or mean-based cutoff: values above the threshold become 1, below become 0. The resulting binary vectors enable extremely fast search using hardware-accelerated Hamming distance via popcount instructions.

Binary quantization trades significant precision for dramatic speed and storage gains. It works best with high-dimensional embeddings (768+ dimensions) where the law of large numbers helps Hamming distance approximate cosine similarity. Rescoring with full-precision vectors on the top candidates recovers most of the lost recall.

Modern implementations like Qdrant's binary quantization and Elasticsearch's dense_vector bit encoding support two-stage search: fast Hamming distance for candidate generation, then float32 rescoring on the shortlist. This pattern achieves near-float32 recall at a fraction of the memory and compute cost.



## Key Concepts

- **1-bit per dimension**: Each float value thresholded to 0 or 1, yielding 32× storage compression
- **Hamming distance**: Count of differing bits computed via CPU popcount instructions
- **Threshold selection**: Mean, median, or learned per-dimension thresholds
- **Two-stage search**: Binary Hamming for candidate generation, float32 rescoring on top-k
- **High-dimensional requirement**: Works best with 768+ dimensions where bit patterns preserve similarity
- **32× memory savings**: Critical for billion-scale vector indexes
- **Recall-rescore trade-off**: Rescoring top-100 to top-500 binary candidates recovers 95%+ recall
- **Quantization-aware training**: Fine-tuning embedding models with binary quantization in the loop


