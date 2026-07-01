---
title: PyTorch SDPA - The Unified Attention API
layout: default
---

# PyTorch SDPA - The Unified Attention API

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [KV Cache & Memory Optimization](/03-inference-optimization-scaling-laws/kv-cache-memory-optimization/) · **PyTorch SDPA - The Unified Attention API**

---

## Overview

**PyTorch Scaled Dot-Product Attention (SDPA)** is the unified attention API introduced in PyTorch 2.0 that automatically selects the fastest available backend for your hardware and input configuration. It replaces manual attention implementations with a single function call that dispatches to Flash Attention, memory-efficient attention, or a math fallback.

Calling `F.scaled_dot_product_attention(Q, K, V, attn_mask=mask, is_causal=True)` triggers automatic backend selection. PyTorch checks input shapes, dtype, GPU capability, and mask type, then routes to the optimal kernel. On Ampere+ GPUs with compatible inputs, this typically selects Flash Attention 2.

SDPA supports both training (full sequence) and inference (with KV cache via `torch.nn.attention.sdpa_kernel` context). It also handles causal masking natively via the `is_causal=True` flag, eliminating manual mask creation. This is the recommended way to implement attention in modern PyTorch code.

## Code Example

```python
with torch.backends.cuda.sdp_kernel(
    enable_flash=True,
    enable_math=True,
    enable_mem_efficient=True,
):
    attn_out = F.scaled_dot_product_attention(q, k, v, is_causal=True)
```

## Key Concepts

- **`F.scaled_dot_product_attention`** - Unified API: `(query, key, value, attn_mask, dropout_p, is_causal, scale)`
- **Automatic backend dispatch** - Selects among `"flash"`, `"mem_efficient"`, `"math"` based on input constraints
- **`is_causal=True`** - Built-in causal masking without manual upper-triangular mask tensors
- **Backend selection** - Controlled via `torch.backends.cuda.sdp_kernel()` context manager or global flags
- **Flash Attention backend** - Used when head_dim ≤ 256, dtype is fp16/bf16, and GPU is Ampere or newer
- **Memory-efficient backend** - Fallback for cases Flash Attention can't handle; still avoids full matrix materialization
- **Math backend** - Pure PyTorch fallback; materializes full attention matrix; slowest but most compatible
- **Drop-in replacement** - Replace manual `softmax(QK^T/√d)V` with SDPA call for immediate speedup

