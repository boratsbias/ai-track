---
title: KV Cache
layout: default
---

# KV Cache

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [KV Cache & Memory Optimization](/03-inference-optimization-scaling-laws/kv-cache-memory-optimization/) · **KV Cache**

---

## Overview

The **KV cache** stores previously computed key and value tensors from attention layers during autoregressive decoding. When generating token `t`, only the new token's Q, K, V are computed; the cached K/V from tokens `1..t-1` are reused directly. This reduces per-step attention compute from O(n) to O(1) in sequence length.

Each transformer layer maintains its own K and V cache, growing by one token per decoding step. For a model with `L` layers, `H` heads, head dimension `d_k`, and sequence length `n`, the total cache size is `2 × L × H × d_k × n × batch_size × bytes_per_element`. For LLaMA-7B at 4096 context, this is approximately 1 GB in fp16.

KV cache management is the primary memory challenge in LLM serving. Techniques like **PagedAttention**, **GQA/MQA**, and **quantized KV cache** exist specifically to reduce this footprint and enable higher concurrency.

## Code Example

```python
# During autoregressive generation, cache past K/V to avoid recomputation
past_key_values = None  # tuple of (K, V) per layer

for token_id in generated_ids:
    outputs = model(
        input_ids=token_id.unsqueeze(0),
        past_key_values=past_key_values,
        use_cache=True,
    )
    past_key_values = outputs.past_key_values
    next_token = outputs.logits[:, -1, :].argmax(dim=-1)
```

## Key Concepts

- **Cache per layer** - Each of the `L` transformer layers stores separate K and V tensors
- **Incremental growth** - Cache appends one new K/V pair per token generated; never recomputes past entries
- **Memory formula** - `2 × num_layers × num_heads × head_dim × seq_len × batch × dtype_bytes`
- **Prefill vs decode** - Prefill processes the prompt in parallel (no cache yet); decode uses cache token-by-token
- **Cache initialization** - Allocated at the start of generation; size determined by max sequence length
- **Multi-request sharing** - Prefix caching allows sharing KV cache across requests with common prefixes
- **Eviction policies** - When memory is full, least-recently-used or lowest-priority caches are evicted
- **Quantized KV cache** - Store K/V in int8 or fp8 to halve memory at minimal quality cost

## Interview Questions

**Q: What is the KV cache and why is it needed during inference?**
A: During autoregressive decoding, each new token needs to attend to all previous tokens. Without caching, we'd recompute K and V for every past token at every step. The KV cache stores previously computed K and V tensors per layer, so each step only computes Q, K, V for the new token and appends K/V to the cache. This reduces per-step attention compute from O(n) to O(1) in sequence length.

**Q: How much memory does the KV cache consume?**
A: The formula is 2 × num_layers × num_kv_heads × head_dim × seq_len × batch_size × bytes_per_element. The factor of 2 is for K and V. For LLaMA-7B at 4096 context in fp16, that's roughly 1 GB per request. At scale with many concurrent requests, KV cache often exceeds model weight memory.

**Q: What's the difference between prefill and decode phases?**
A: Prefill processes the entire input prompt in parallel—all tokens computed at once, no cache yet. This is compute-bound. Decode generates one token at a time using the KV cache, appending one K/V pair per step. Decode is memory-bandwidth-bound. Optimizing serving requires balancing both phases for throughput and latency.

**Q: How do GQA and quantized KV cache reduce memory pressure?**
A: GQA shares K/V heads across multiple query heads, reducing cache by num_heads/num_kv_heads (e.g., 4× with 8 KV heads for 32 Q heads). Quantized KV cache stores K/V in int8 or fp8 instead of fp16, halving memory. PagedAttention manages cache allocation dynamically like virtual memory, reducing fragmentation and enabling higher concurrency.

