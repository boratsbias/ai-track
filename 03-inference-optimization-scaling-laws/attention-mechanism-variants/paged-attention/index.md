---
title: PagedAttention
layout: default
---

# PagedAttention

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Attention Mechanism Variants](/03-inference-optimization-scaling-laws/attention-mechanism-variants/) · **PagedAttention**

---

## Overview

**PagedAttention**, introduced by vLLM (Kwon et al., 2023), applies virtual memory concepts to KV cache management. Instead of allocating contiguous GPU memory for each request's KV cache, PagedAttention divides the cache into fixed-size **blocks** (pages) stored in non-contiguous physical memory, managed by a block table mapping logical to physical blocks.

This eliminates memory fragmentation and over-allocation. Naive serving pre-allocates cache for `max_seq_len`, wasting memory on short requests. PagedAttention allocates blocks on demand, achieving near-zero waste. It also enables **prefix sharing**-requests with common prefixes (e.g., same system prompt) share physical blocks, further reducing memory.

PagedAttention is the core innovation behind vLLM's high throughput. Combined with continuous batching and optimized CUDA kernels, it enables serving 2–4× more concurrent requests on the same GPU compared to naive implementations.

## Key Concepts

- **Block-based allocation** - KV cache split into fixed-size blocks (e.g., 16 tokens); allocated on demand
- **Block table** - Logical-to-physical mapping, analogous to virtual memory page tables in OS design
- **Memory de-fragmentation** - Non-contiguous blocks eliminate gaps from variable-length sequences
- **On-demand growth** - Blocks allocated as sequences grow; no pre-allocation for max sequence length
- **Prefix sharing (Copy-on-Write)** - Shared prompt prefixes reference the same physical blocks across requests
- **Near-zero waste** - Internal fragmentation limited to partially filled last block per sequence
- **Continuous batching** - New requests join ongoing batch without waiting for all to finish
- **vLLM integration** - Default memory manager in vLLM; transparent to model architecture

