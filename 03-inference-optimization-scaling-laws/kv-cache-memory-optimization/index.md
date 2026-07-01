---
title: KV Cache & Memory Optimization
layout: default
---

# KV Cache & Memory Optimization

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [KV Cache & Memory Optimization](/03-inference-optimization-scaling-laws/kv-cache-memory-optimization/)

---

## Overview

Autoregressive decoding recomputes key-value projections for every prior token at each step-a quadratic waste that KV caching eliminates. This section covers the memory math, cache management, and kernel-level optimizations that make long-context inference feasible.

Mastering KV cache design is prerequisite to serving LLMs with acceptable latency and GPU memory utilization.

## Key Concepts

- Diagnose the naive decoding problem and its O(n²) recomputation cost
- Implement KV caching to store and reuse past key-value tensors
- Calculate per-layer KV cache memory for varying sequence lengths and batch sizes
- Apply FlashAttention for IO-aware, memory-efficient attention kernels
- Use PyTorch SDPA as a unified API for optimized attention backends
- Trade off cache precision (FP16 vs FP8) against memory and quality
- Plan GPU memory budgets for concurrent requests with paged cache strategies

## Topics

- [The Naive Decoding Problem](./naive-decoding-problem/)
- [KV Cache](./kv-cache/)
- [KV Cache Memory Math](./kv-cache-memory-math/)
- [Flash Attention](./flash-attention/)
- [PyTorch SDPA - The Unified Attention API](./pytorch-sdpa/)
