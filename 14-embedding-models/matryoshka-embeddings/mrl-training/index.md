---
title: How MRL Training Works
layout: default
---

# How MRL Training Works

[Home](/) · [Module 14](/14-embedding-models/) · [Matryoshka Embeddings (MRL)](/14-embedding-models/matryoshka-embeddings/) · **How MRL Training Works**

---

## Overview

MRL training modifies the standard contrastive embedding training loop to optimize similarity rankings at multiple dimensional truncation points simultaneously. Instead of a single loss computed on the full embedding, MRL applies contrastive loss at each configured prefix length (e.g., 64, 128, 256, 512, and full 768 dimensions).

The training objective is a weighted sum of contrastive losses at each scale. For a batch of (query, positive, negatives) triplets, the model computes InfoNCE loss using embeddings truncated to each target dimension. Early dimensions receive strong gradient signals to capture globally discriminative features, while later dimensions learn finer distinctions that improve full-dimension ranking.

Implementation requires minimal changes to standard contrastive training: after the pooling layer produces the full embedding, slice it to each target dimension, L2-normalize each slice, and compute loss. The `MatryoshkaLoss` wrapper in sentence-transformers encapsulates this pattern. Dimension weights can be uniform or emphasize certain scales.

Training time increases modestly (~20%) compared to standard contrastive training because each forward pass computes multiple losses. However, the resulting model replaces what would otherwise require training and maintaining separate models at each dimension-a net savings in total training and operational cost.

## Key Concepts

- **Multi-scale contrastive loss**: InfoNCE computed at each truncation point; losses summed with optional weights
- **Prefix slicing**: After pooling, embedding[:k] is L2-normalized and used for loss at dimension k
- **Dimension schedule**: Common set: {64, 128, 256, 512, 768}; must include full dimension
- **MatryoshkaLoss wrapper**: sentence-transformers class wrapping any base loss with multi-dimension support
- **Gradient flow**: Gradients from all dimension losses backprop through shared encoder layers
- **Early dimension pressure**: Losses at small k force model to prioritize most discriminative features first
- **Training from scratch vs. fine-tune**: MRL can be applied during initial training or fine-tuned onto existing models
- **Hyperparameter tuning**: Dimension weights and which dimensions to include affect the accuracy-speed tradeoff curve

