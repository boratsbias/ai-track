---
title: Multi-Query Attention (MQA)
layout: default
---

# Multi-Query Attention (MQA)

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Attention Mechanism Variants](/03-inference-optimization-scaling-laws/attention-mechanism-variants/) · **Multi-Query Attention (MQA)**

---

## Overview

**Multi-Query Attention (MQA)** reduces KV cache memory by sharing a single set of K and V projections across all attention heads, while keeping separate Q projections per head. Instead of `H` independent K/V pairs, MQA stores just one K and one V vector per token per layer, reducing cache size by a factor of `H`.

Introduced by Shazeer (2019) and adopted in PaLM and Falcon models, MQA dramatically improves inference throughput by reducing memory bandwidth requirements during decoding. The tradeoff is a modest quality degradation compared to MHA, as heads can no longer attend to different key-value representations.

MQA is most beneficial at scale-when serving many concurrent requests where KV cache memory is the bottleneck. For single-request latency, the benefit is smaller. It represents the most aggressive cache reduction before the quality impact becomes significant.

## Key Concepts

- **Shared K/V projections** - One `W_K` and `W_V` shared across all heads; separate `W_Q` per head
- **Cache reduction** - KV cache size divided by `num_heads` (e.g., 32× reduction for 32-head model)
- **Broadcasting at attention** - Each head's Q attends to the same K/V; only query projections differ
- **Quality tradeoff** - ~1-2% perplexity increase vs MHA; acceptable for most production use cases
- **PaLM and Falcon** - Notable models using MQA for inference-optimized serving
- **Inference throughput** - Reduced memory bandwidth enables larger batch sizes and higher tokens/sec
- **Training compatibility** - Can uptrain from MHA checkpoint by repeating K/V heads to match Q heads
- **Middle ground** - GQA (Grouped-Query Attention) interpolates between MHA and MQA

