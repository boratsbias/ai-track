---
title: Patch Embedding
layout: default
---

# Patch Embedding

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/) · **Patch Embedding**

---

## Overview

Patch embedding converts each image patch from raw pixel values into a dense vector representation suitable for transformer processing. A learnable linear projection maps a flattened patch (e.g., 16×16×3 = 768 values for RGB) to the model's hidden dimension (e.g., 768 or 1024), producing one token per patch.

In practice, patch embedding is implemented as a convolution with kernel size and stride equal to patch size-an efficient way to partition the image and project simultaneously. A 224×224 image with 16×16 patches yields 196 patch tokens (14×14 grid); each passes through the same projection weights, analogous to word embedding lookup in NLP.

Patch embedding is the vision equivalent of tokenization plus embedding in language models. The quality and dimensionality of these initial representations affect all downstream attention layers-poor patch projections cannot be fully recovered by deeper transformer blocks.

Some architectures add overlapping patches or hierarchical patch merging (Swin Transformer) to reintroduce multi-scale spatial structure that flat patch embedding lacks.

## Key Concepts

- **Linear projection**: Flattened patch pixels multiplied by learnable weight matrix to hidden dimension.
- **Convolution implementation**: Patch size = kernel size = stride achieves partition-and-project in one operation.
- **Token count formula**: (H/P) × (W/P) patches for image height H, width W, patch size P.
- **Shared projection weights**: Same embedding matrix applied to every patch-position handled separately.
- **Hidden dimension**: Embedding size matches transformer model dimension (e.g., 768 for ViT-Base).
- **No inter-patch mixing**: Embedding is per-patch; spatial interaction begins in attention layers.
- **Overlapping patches**: Alternative designs use overlapping windows for smoother spatial transitions.
- **Hierarchical embedding**: Swin and similar models merge patches across stages for multi-scale features.

