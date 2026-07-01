---
title: KV Cache Memory Math
layout: default
---

# KV Cache Memory Math

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [KV Cache & Memory Optimization](/03-inference-optimization-scaling-laws/kv-cache-memory-optimization/) · **KV Cache Memory Math**

---

## Overview

KV cache memory consumption is the primary constraint on **batch size and context length** in LLM inference. Understanding the math lets you estimate GPU memory requirements, plan serving capacity, and evaluate optimization techniques before deployment.

For a decoder-only transformer, the KV cache size per request is: `2 × n_layers × n_kv_heads × head_dim × seq_len × dtype_bytes`. The factor of 2 accounts for both K and V tensors. With Grouped-Query Attention (GQA), `n_kv_heads < n_heads`, directly reducing cache size. Quantization (fp16 → int8) halves the dtype factor.

At scale, these numbers compound quickly. Serving 100 concurrent requests on LLaMA-70B with 8192 context in fp16 requires roughly 100 × 40 GB = 4 TB of KV cache memory alone-far exceeding any single GPU. This math drives architectural choices like MQA/GQA and systems innovations like PagedAttention.

## Key Concepts

- **Base formula** - `KV_cache = 2 × L × H_kv × d_k × seq_len × batch × bytes_per_elem`
- **LLaMA-7B example** - 32 layers × 32 heads × 128 dim × 4096 seq × 2 bytes ≈ 1 GB per request
- **GQA reduction** - Using 8 KV heads instead of 32 reduces cache by 4× with minimal quality loss
- **fp16 vs int8** - fp16 uses 2 bytes/elem; int8 uses 1 byte; fp8 uses 1 byte with better precision than int8
- **Batch scaling** - Cache memory scales linearly with concurrent requests; the primary limit on throughput
- **Context length scaling** - Doubling max context doubles cache per request; 128K context is 32× a 4K context
- **Total GPU memory** - Model weights + KV cache + activations + overhead must fit in available VRAM
- **Capacity planning** - `max_concurrent_requests = GPU_memory / (model_weights + kv_cache_per_request)`

## Interview Questions

**Q: How do you estimate KV cache memory for a given model and context length?**
A: Use the formula: 2 × num_layers × num_kv_heads × head_dim × seq_len × batch_size × dtype_bytes. For LLaMA-7B: 2 × 32 × 32 × 128 × 4096 × 2 bytes ≈ 1 GB per request in fp16. With GQA (8 KV heads instead of 32), that drops to ~256 MB—a 4× reduction.

**Q: Why does KV cache become the bottleneck at scale, not model weights?**
A: Model weights are fixed regardless of how many requests you serve—they're loaded once and shared. KV cache scales linearly with concurrent requests and context length. Serving 100 concurrent LLaMA-70B requests at 8192 context can require ~4 TB of KV cache alone, far exceeding any single GPU, while the 140 GB of weights fit on 2 GPUs.

**Q: How does context length scaling affect serving capacity?**
A: KV cache memory scales linearly with context length. Doubling max context from 4K to 8K doubles cache per request, halving max concurrent requests on the same hardware. Going from 4K to 128K is a 32× increase—this is why long-context serving requires GQA, cache quantization, or PagedAttention.

**Q: How do you plan GPU capacity for an LLM serving deployment?**
A: Calculate total memory needed as model weights plus KV cache per request times expected concurrency, plus overhead for activations and fragmentation. Then max_concurrent_requests = available_GPU_memory / (weights + kv_cache_per_request). This math drives choices like GQA grouping ratio, int8 KV cache, and whether to use tensor parallelism across GPUs.

