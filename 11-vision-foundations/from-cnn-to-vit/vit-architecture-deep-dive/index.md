---
title: ViT Architecture Deep Dive
layout: default
---

# ViT Architecture Deep Dive

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/) · **ViT Architecture Deep Dive**

---

## Overview

The Vision Transformer (ViT) architecture, introduced by Dosovitskiy et al. (2020), applies a pure transformer encoder directly to image patch sequences for classification. The pipeline: split image into patches → linearly embed patches → add positional embeddings and CLS token → pass through L transformer encoder layers → classify via linear head on CLS output.

ViT-Base with 12 layers and 768 hidden dimension, trained on JFT-300M, matched or exceeded ResNet performance when pre-trained at sufficient scale. Without large-scale pre-training, ViT underperforms CNNs on smaller datasets-a consequence of weaker inductive biases requiring more data to compensate.

Key architectural components include patch embedding (convolutional partition), learnable 1D positional embeddings (including CLS), standard multi-head self-attention blocks with MLP sublayers, and layer normalization. No convolutions appear in the core architecture-making ViT a fundamentally different visual processing paradigm from ResNets.

Subsequent variants (DeiT, Swin, BEiT, DINO) address data efficiency, hierarchical features, masked pre-training, and self-supervised learning-extending the core ViT design for broader vision tasks.

## Key Concepts

- **Patch → embed → encode → classify**: Core ViT pipeline in four stages.
- **No convolutions in encoder**: Pure attention-based processing unlike all prior dominant vision architectures.
- **CLS-based classification**: Global image representation extracted from classification token final state.
- **Scale-dependent performance**: Requires large pre-training (JFT, ImageNet-21k) to surpass CNNs.
- **Quadratic attention cost**: O(n²) in patch count limits high-resolution inputs without modifications.
- **ViT scaling tiers**: Base (86M), Large (307M), Huge (632M) parameters at standard configurations.
- **Pre-training dependency**: ViT quality heavily depends on pre-training dataset scale and method.
- **Variant ecosystem**: DeiT, Swin, BEiT, DINO extend core design for efficiency and self-supervision.

