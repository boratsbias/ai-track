---
title: From CNN to ViT Architecture
layout: default
---

# From CNN to ViT Architecture

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/)

---

## Overview

Vision Transformers apply the transformer architecture to images by splitting them into fixed-size patches and processing the resulting token sequence. This section covers the full ViT pipeline from patch embedding through transformer encoder layers.

Understanding ViT mechanics is essential for working with any modern vision or vision-language model.

## Key Concepts

- Contrast CNN locality and translation equivariance with ViT's global attention
- Implement the patch embedding layer that converts image regions to token vectors
- Explain the CLS token's role in aggregating global image representation
- Apply 2D positional encodings for spatial structure in visual token sequences
- Configure transformer encoder layers for visual token processing
- Analyze ViT architecture hyperparameters: patch size, model depth, embedding dimension
- Evaluate ViT data efficiency and the role of pre-training scale

## Topics

- [From CNN to Vision Transformer](./cnn-to-vision-transformer/)
- [ViT Architecture Deep Dive](./vit-architecture-deep-dive/)
- [Image as a Sequence of Patches](./image-as-sequence-of-patches/)
- [Patch Embedding](./patch-embedding/)
- [The CLS Token](./cls-token/)
- [Positional Encoding for 2D Inputs](./positional-encoding-2d/)
- [Transformer Encoder on Visual Tokens](./transformer-encoder-visual-tokens/)
