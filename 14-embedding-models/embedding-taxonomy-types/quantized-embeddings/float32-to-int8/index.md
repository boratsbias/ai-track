---
title: Float32 → Int8 / Uint8
layout: default
---

# Float32 → Int8 / Uint8

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Float32 → Int8 / Uint8**

---

## Overview

Converting float32 embeddings to int8/uint8 is the most common and practical quantization path for production vector indexes. The process takes pretrained float32 vectors and maps each dimension's value to an 8-bit integer using per-dimension scaling parameters derived from calibration data.

The standard scalar quantization formula is: `q = round((x - min) / (max - min) * 255)` for uint8, or centered around zero for int8. Dequantization reverses this: `x_approx = q / 255 * (max - min) + min`. Dot products on quantized vectors approximate float32 dot products, especially when query vectors remain in float32 (asymmetric quantization).

Calibration is critical: compute min and max values per dimension across a representative sample of your corpus embeddings (typically 10,000–100,000 vectors). Outlier dimensions with extreme ranges can dominate quantization error, so clipping to percentile bounds (e.g., 1st–99th percentile) often improves results.

Most embedding pipelines quantize at index time, storing int8 vectors in the database while keeping the float32 originals for occasional reindexing. Query embeddings are typically kept in float32 for maximum search accuracy against quantized document vectors.

## Key Concepts

- **Per-dimension scaling**: Each of the 768 dimensions gets its own min/max calibration parameters
- **uint8 range**: Values mapped to [0, 255]; int8 range: [−128, 127]
- **Asymmetric quantization**: Query in float32, documents in int8; DB computes mixed-precision dot product
- **Calibration sample**: 10K–100K representative embeddings determine per-dimension bounds
- **Percentile clipping**: Use 1st/99th percentile instead of absolute min/max to handle outlier dimensions
- **Quantization error**: Measured as cosine similarity difference between float and dequantized vectors; target <0.01
- **Storage savings**: 768-dim float32 (3 KB) → int8 (768 bytes) per document
- **No retraining needed**: Quantization is post-hoc; any float32 embedding model can be quantized

