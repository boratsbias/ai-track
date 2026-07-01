---
title: The Naive Decoding Problem
layout: default
---

# The Naive Decoding Problem

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [KV Cache & Memory Optimization](/03-inference-optimization-scaling-laws/kv-cache-memory-optimization/) · **The Naive Decoding Problem**

---

## Overview

During autoregressive decoding, a naive implementation recomputes the full attention computation for every new token-reprocessing the entire prefix from scratch at each step. For a sequence of length `n`, this results in O(n²) total compute across all decoding steps, making generation prohibitively slow for long outputs.

The root cause is redundant computation: when generating token `t`, the key and value vectors for tokens `1..t-1` are identical to what was computed in the previous step. Yet naive decoding throws them away and recomputes everything. For a 4096-token generation with a 32-layer, 32-head model, this wastes orders of magnitude in FLOPs and memory bandwidth.

Understanding this problem motivates the **KV cache**-the foundational optimization that makes LLM inference practical at scale. Every production inference system (vLLM, TensorRT-LLM, llama.cpp) builds on caching to eliminate this redundancy.

## Key Concepts

- **Autoregressive decoding loop** - Generate one token at a time, append to sequence, repeat until EOS or max length
- **Redundant recomputation** - Each step reprocesses all previous tokens through every transformer layer
- **O(n²) total decode cost** - Naive approach scales quadratically with output length across all steps
- **Prefix stability** - K and V vectors for past tokens never change once computed (under causal attention)
- **Memory bandwidth bottleneck** - Re-reading all weights and activations each step saturates GPU memory bandwidth
- **Latency impact** - Naive decoding makes long-form generation (4K+ tokens) impractically slow
- **Batch amplification** - Problem worsens with concurrent requests; each adds full prefix recomputation
- **Motivation for KV cache** - Caching past K/V pairs reduces per-step cost from O(n) to O(1) in sequence length

