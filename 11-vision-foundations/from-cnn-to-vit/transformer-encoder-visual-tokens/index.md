---
title: Transformer Encoder on Visual Tokens
layout: default
---

# Transformer Encoder on Visual Tokens

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/) · **Transformer Encoder on Visual Tokens**

---

## Overview

Applying the standard transformer encoder to visual tokens means stacking identical blocks of multi-head self-attention and feed-forward networks on the patch sequence (plus CLS token). Each block lets every visual token exchange information with every other token, building increasingly abstract representations layer by layer.

The encoder architecture is largely identical to NLP transformers: pre-norm or post-norm layer normalization, residual connections, GELU activations in MLP blocks, and multi-head attention with learned Q, K, V projections. The main difference is input modality-patch embeddings with 2D positional encoding instead of word embeddings with 1D positions.

Depth (number of layers) and width (hidden dimension, head count) follow scaling laws similar to language models: ViT-Base (12 layers, 768 dim), ViT-Large (24 layers, 1024 dim), ViT-Huge (32 layers, 1280 dim). Deeper encoders capture more abstract visual concepts but require more data and compute to train effectively.

The encoder output-final hidden states for CLS and all patch tokens-feeds task-specific heads: classification linear layer on CLS, or full patch token maps for dense prediction tasks.

## Key Concepts

- **Identical block stacking**: Repeated transformer encoder layers with same architecture throughout.
- **Multi-head self-attention**: Each patch attends to all patches including CLS at every layer.
- **Feed-forward sublayer**: Two-layer MLP with expansion ratio (typically 4× hidden dim) per block.
- **Residual connections**: Add input of each sublayer to its output for gradient flow stability.
- **Layer normalization**: Pre-norm (before attention/MLP) standard in modern ViT implementations.
- **Scaling variants**: Base/Large/Huge differ in depth, width, and head count.
- **Output representations**: Final layer produces contextualized embeddings for CLS and each patch.
- **Task heads**: Classification, detection, or segmentation heads consume encoder outputs differently.

