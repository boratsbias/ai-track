---
title: The Attention Mechanism
layout: default
---

# The Attention Mechanism

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **The Attention Mechanism**

---

## Overview

The attention mechanism allows a model to dynamically weigh the importance of different input elements when producing an output. Instead of compressing an entire sequence into a single fixed vector (as RNNs do), attention computes a **context-aware representation** by taking a weighted sum over all positions.

At its core, attention answers the question: "Given my current query, which parts of the input should I focus on?" This is computed using three learned projections-**Query (Q)**, **Key (K)**, and **Value (V)**-derived from the input embeddings. The compatibility between queries and keys determines attention weights, which then scale the values.

Attention is what gives transformers their ability to model long-range dependencies in parallel. Unlike recurrence, every token can directly attend to every other token in a single layer, making the effective path length O(1) rather than O(n). This parallelizability is the primary reason transformers replaced RNNs for large-scale language modeling.



## Code Example

```python
import torch
import torch.nn.functional as F

def scaled_dot_product_attention(Q, K, V, mask=None):
    d_k = Q.size(-1)
    scores = torch.matmul(Q, K.transpose(-2, -1)) / (d_k ** 0.5)
    if mask is not None:
        scores = scores.masked_fill(mask == 0, float("-inf"))
    weights = F.softmax(scores, dim=-1)
    return torch.matmul(weights, V), weights
```

## Key Concepts

- **Query, Key, Value (QKV)** - Three linear projections that enable content-based addressing of sequence positions
- **Attention scores** - Dot products between Q and K vectors, measuring compatibility between positions
- **Softmax normalization** - Converts raw scores into a probability distribution over positions that sums to 1
- **Weighted sum** - The output is a convex combination of value vectors, weighted by attention scores
- **Scaled dot-product attention** - Scores are divided by `√d_k` to prevent softmax saturation in high dimensions
- **Content-based addressing** - Unlike fixed positional access, attention routes information based on learned similarity
- **Parallel computation** - All attention weights for a sequence are computed simultaneously via matrix multiplication
- **Long-range dependencies** - Any token can attend to any other token regardless of distance in the sequence

## Interview Questions

**Q: Walk me through how scaled dot-product attention works.**
A: We project the input into Query, Key, and Value matrices, then compute attention scores as the dot product of Q and K, scaled by √d_k to prevent softmax saturation. Softmax turns those scores into weights that sum to 1, and we take a weighted sum of the Value vectors. The result is a context-aware representation where each position pulls information from the most relevant parts of the sequence.

**Q: Why do we divide attention scores by √d_k?**
A: Without scaling, dot products grow in magnitude as d_k increases, pushing softmax into regions with extremely small gradients. Dividing by √d_k keeps score variance roughly stable across dimensions, which makes training more stable and prevents one or two positions from dominating the attention distribution early in training.

**Q: How does attention differ from how RNNs handle long-range dependencies?**
A: RNNs propagate information sequentially, so distant tokens are separated by O(n) steps and suffer from vanishing gradients. Attention lets every token directly attend to every other token in one layer, giving an effective path length of O(1). That parallelizability is why transformers replaced RNNs for large-scale language modeling.

**Q: What is the computational complexity of standard attention?**
A: For a sequence of length n and head dimension d_k, computing the full attention matrix is O(n² · d_k) in compute and O(n²) in memory for the score matrix. This quadratic scaling in sequence length is the main bottleneck for long-context models and motivates optimizations like Flash Attention and sparse attention variants.

