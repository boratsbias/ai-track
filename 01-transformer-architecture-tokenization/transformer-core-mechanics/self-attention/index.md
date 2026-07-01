---
title: Self Attention
layout: default
---

# Self Attention

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Self Attention**

---

## Overview

Self-attention is a special case of attention where the **Query, Key, and Value** all come from the same sequence. Each token attends to every other token-including itself-to build a context-rich representation. This allows the model to capture relationships like subject-verb agreement, coreference, and syntactic structure within a single layer.

The computation proceeds as follows: input embeddings are projected into Q, K, and V matrices. Attention scores are computed as `QK^T / √d_k`, passed through softmax, and multiplied by V. The result is a new representation for each token that incorporates information from the entire sequence, weighted by relevance.

Self-attention is the fundamental building block of every transformer variant. In encoder-only models it is bidirectional (all positions visible), while in decoder-only models it is masked so each token only attends to previous positions, preserving autoregressive generation.



## Code Example

```python
# Self-attention: Q, K, V all come from the same input sequence
x = torch.randn(1, 10, 512)  # batch, seq_len, d_model
W_q, W_k, W_v = [torch.randn(512, 64) for _ in range(3)]
Q, K, V = x @ W_q, x @ W_k, x @ W_v
out, attn = scaled_dot_product_attention(Q, K, V)
```

## Key Concepts

- **Self-attention formula** - `Attention(Q,K,V) = softmax(QK^T / √d_k) · V`
- **Bidirectional self-attention** - Used in encoders; every token sees all other tokens in both directions
- **Causal masking** - Used in decoders; upper-triangular mask prevents attending to future tokens
- **Sequence mixing** - Self-attention replaces recurrence for mixing information across sequence positions
- **Quadratic complexity** - Attention over `n` tokens requires O(n²) compute and memory in sequence length
- **Residual connections** - Self-attention output is added back to the input via skip connections for stable training
- **Layer normalization** - Applied before or after attention sublayers to stabilize activations (Pre-LN vs Post-LN)
- **Single-head vs multi-head** - Self-attention can use one or multiple parallel attention heads (see Multihead Attention)

## Interview Questions

**Q: What is self-attention and how does it differ from cross-attention?**
A: In self-attention, Q, K, and V all come from the same sequence, so each token attends to other tokens in that sequence to build contextualized representations. Cross-attention uses queries from one sequence and keys/values from another—typically the decoder attending to encoder output. Self-attention captures intra-sequence relationships; cross-attention links separate input and output sequences.

**Q: Why do decoder-only models use a causal mask during self-attention?**
A: Causal masking prevents each token from attending to future positions, preserving the autoregressive property that token t only depends on tokens 1 through t-1. Without it, the model could "cheat" during training by peeking at the answer. At inference, this matches how we generate one token at a time from left to right.

**Q: What is the time and memory complexity of self-attention?**
A: Self-attention over n tokens requires O(n²) compute and memory because every token pair gets an attention score. For long sequences this becomes the dominant cost. Techniques like Flash Attention reduce memory to O(n) while keeping exact results, and GQA/MQA reduce KV cache size during decoding.

**Q: When would you use bidirectional vs causal self-attention?**
A: Bidirectional self-attention is for encoders where the full input is available upfront—classification, embedding, or understanding tasks. Causal self-attention is for decoders and decoder-only LLMs where we generate autoregressively. Encoder-only models like BERT use bidirectional; GPT-style models use causal throughout.

