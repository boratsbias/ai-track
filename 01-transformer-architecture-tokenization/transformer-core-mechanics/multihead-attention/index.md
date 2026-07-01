---
title: Multihead Attention
layout: default
---

# Multihead Attention

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Multihead Attention**

---

## Overview

Multi-head attention runs several self-attention operations **in parallel**, each with its own learned Q, K, V projections. Instead of a single attention pattern, the model learns multiple complementary views of the relationships between tokens-one head might capture syntactic dependencies while another tracks semantic similarity.

Each head operates in a lower-dimensional subspace (`d_k = d_model / num_heads`). The outputs of all heads are concatenated and passed through a final linear projection back to `d_model` dimensions. This design gives the model more representational capacity without increasing the per-head dimensionality.

The standard configuration uses 8–128 heads depending on model size. More heads allow finer-grained attention patterns but increase compute. Modern LLMs typically use 32–64 heads for models in the 7B–70B parameter range.

## Key Concepts

- **Parallel attention heads** - Multiple independent QKV projections run simultaneously on the same input
- **`num_heads`** - Hyperparameter controlling how many attention patterns the model learns in parallel
- **`d_k` and `d_v`** - Per-head key/value dimensions, typically `d_model / num_heads`
- **Concatenation** - Head outputs are concatenated along the feature dimension before the output projection
- **Output projection (`W_O`)** - Final linear layer mixing information across heads back into `d_model` space
- **Diverse attention patterns** - Different heads specialize in different linguistic or structural relationships
- **Compute cost** - Total FLOPs are similar to single-head attention with full `d_model` dimension
- **Head pruning** - Research shows many heads can be removed at inference with minimal quality loss

## Interview Questions

**Q: Why use multi-head attention instead of a single attention head with full d_model dimension?**
A: Multiple heads let the model learn different attention patterns in parallel—one head might track syntax, another semantic similarity, another positional patterns. Each head operates in a lower-dimensional subspace (d_k = d_model / num_heads), so total compute is similar to single-head attention but representational capacity is much higher because heads can specialize independently.

**Q: How do you split and combine heads in multi-head attention?**
A: We project input to Q, K, V, then reshape from [batch, seq, d_model] to [batch, num_heads, seq, d_k]. Each head runs attention independently. Outputs are transposed back, concatenated along the feature dimension, and passed through a final linear projection W_O to mix information across heads back into d_model space.

**Q: How do you choose the number of attention heads?**
A: It's typically tied to model size—d_k = d_model / num_heads is kept in a reasonable range (64–128). Larger models use more heads (32–64 for 7B–70B models). Too few heads limit pattern diversity; too many make each head's subspace too small. It's an architecture hyperparameter tuned empirically, and research shows many heads can be pruned at inference with minimal quality loss.

**Q: Does multi-head attention increase compute cost compared to single-head?**
A: Total FLOPs are roughly the same because each head uses d_k = d_model / num_heads instead of full d_model. The main overhead is the extra projection layers and reshaping. The benefit is representational diversity, not raw compute savings—you get more expressive attention patterns for similar cost.

