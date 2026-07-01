---
title: Positional Encoding for 2D Inputs
layout: default
---

# Positional Encoding for 2D Inputs

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/) · **Positional Encoding for 2D Inputs**

---

## Overview

Positional encoding tells transformer models where each token sits in the input sequence. For images tokenized as patches, positional information must encode 2D spatial layout-unlike 1D text where simple learned or sinusoidal indices suffice. ViT uses learnable positional embeddings: one vector per patch position, added to patch embeddings before the first transformer layer.

Standard ViT adds a positional embedding for the CLS token plus one for each patch position in the fixed grid (e.g., 197 embeddings for 196 patches plus CLS at 224×224 resolution). These embeddings are learned end-to-end, capturing spatial relationships the model needs for visual reasoning.

Fixed-resolution training limits positional embeddings to one grid size. Interpolation of positional embeddings enables fine-tuning at higher resolution-a common technique where patch grid embeddings are resized bicubically when input image size changes.

Alternative 2D encoding schemes include sinusoidal functions of (x, y) coordinates, relative positional biases in attention (Swin, ALiBi-style), and rotary position embeddings adapted for 2D-each addressing limitations of absolute learned embeddings at variable resolution.

## Key Concepts

- **Learnable absolute embeddings**: One vector per patch grid position, trained with model weights.
- **2D grid mapping**: Patch positions mapped from 2D image coordinates to 1D sequence indices.
- **Added to patch embeddings**: Positional info injected before first attention layer via element-wise addition.
- **CLS position embedding**: Separate learned embedding for classification token position.
- **Resolution interpolation**: Bicubic resize of positional grid when fine-tuning at different image sizes.
- **Fixed training resolution**: Original ViT trained at single resolution; positional embeddings tied to grid size.
- **Relative position alternatives**: Swin, DeiT variants use relative biases instead of absolute embeddings.
- **Spatial inductive bias partial recovery**: Positional encoding partially restores spatial awareness lost vs CNNs.

