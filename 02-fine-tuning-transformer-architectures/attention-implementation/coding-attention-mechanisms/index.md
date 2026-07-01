---
title: Coding Attention Mechanisms
layout: default
---

# Coding Attention Mechanisms

[Home](/) · [Module 02](/02-fine-tuning-transformer-architectures/) · [Attention Implementation](/02-fine-tuning-transformer-architectures/attention-implementation/) · **Coding Attention Mechanisms**

---

## Overview

Implementing attention from scratch is essential for understanding how transformers work internally and for building custom architectures. A from-scratch implementation involves the QKV projection matrices, scaled dot-product attention, multi-head splitting and concatenation, causal masking, and optional optimizations like Flash Attention integration.

In PyTorch, attention is typically built using `nn.Linear` for projections, tensor reshaping for multi-head splitting (`view`/`reshape` + `transpose`), and either manual softmax attention or `torch.nn.functional.scaled_dot_product_attention` for fused, optimized computation. Understanding the raw implementation makes it clear what optimized libraries are doing under the hood.

Coding attention mechanisms also reveals common pitfalls: incorrect mask broadcasting, forgetting to scale by `√d_k`, wrong head dimension splitting, and not handling padding masks. These bugs often produce silently degraded model quality rather than hard errors.

## Code Example

```python
class MultiHeadAttention(nn.Module):
    def __init__(self, d_model, n_heads):
        super().__init__()
        self.n_heads = n_heads
        self.d_k = d_model // n_heads
        self.W_qkv = nn.Linear(d_model, 3 * d_model)

    def forward(self, x, mask=None):
        B, T, C = x.shape
        qkv = self.W_qkv(x).chunk(3, dim=-1)
        q, k, v = [t.view(B, T, self.n_heads, self.d_k).transpose(1, 2) for t in qkv]
        out, _ = scaled_dot_product_attention(q, k, v, mask)
        return out.transpose(1, 2).contiguous().view(B, T, C)
```

## Key Concepts

- **QKV linear projections** - Three `nn.Linear(d_model, d_model)` layers projecting input to query, key, value
- **Multi-head reshaping** - Split `d_model` into `num_heads × d_k` via `view` and `transpose` operations
- **Scaled dot-product** - `softmax(QK^T / √d_k) · V` with optional dropout on attention weights
- **Causal mask creation** - `torch.triu(torch.ones(T,T), diagonal=1).bool()` applied before softmax
- **Padding mask** - Boolean mask preventing attention to padded positions in batched sequences
- **`F.scaled_dot_product_attention`** - PyTorch fused SDPA with automatic backend selection (Flash, memory-efficient)
- **Output projection** - Final `nn.Linear(d_model, d_model)` after concatenating multi-head outputs
- **Numerical stability** - Masked positions set to `-inf` before softmax; use `-1e9` if `-inf` causes NaN in fp16

## Interview Questions

**Q: Walk me through implementing multi-head attention from scratch.**
A: Start with a linear layer projecting input to Q, K, V. Reshape from [batch, seq, d_model] to [batch, num_heads, seq, d_k] via view and transpose. Compute scaled dot-product attention per head, transpose back, concatenate heads, and apply a final output projection. The key details are correct head splitting, scaling by √d_k, and proper mask broadcasting.

**Q: What are common bugs when implementing attention?**
A: The most frequent issues are incorrect mask broadcasting (mask shape doesn't align with score dimensions), forgetting to scale by √d_k, wrong head dimension splitting so d_model isn't evenly divisible by num_heads, and not handling padding masks for batched sequences. These often cause silently degraded quality rather than hard errors, making them tricky to debug.

**Q: When would you use `F.scaled_dot_product_attention` vs a manual implementation?**
A: Use PyTorch's fused SDPA in production—it automatically selects the best backend (Flash Attention, memory-efficient, or math) and handles optimizations internally. Implement manually when you need custom attention variants, are learning how transformers work, or need fine-grained control over masking and dropout that the fused API doesn't expose.

**Q: How do you create and apply a causal mask correctly?**
A: Create an upper-triangular boolean mask of shape [seq_len, seq_len] where future positions are True (or 0). Before softmax, set masked positions to -inf so their softmax weight becomes zero. The mask must broadcast correctly across batch and head dimensions—typically shape [1, 1, seq, seq] or [batch, 1, seq, seq] for padding-aware masks.

