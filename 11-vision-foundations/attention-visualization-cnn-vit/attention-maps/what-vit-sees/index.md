---
title: What ViT Sees
layout: default
---

# What ViT Sees

[Home](/) · [Module 11](/11-vision-foundations/) · [Attention Visualization & CNN vs ViT Tradeoffs](/11-vision-foundations/attention-visualization-cnn-vit/) · **What ViT Sees**

---

## Overview

"What ViT sees" explores the visual information Vision Transformers extract and prioritize at different layers and attention heads-revealing how patch-based attention builds an understanding of image content. Early layers typically attend to local textures, edges, and color boundaries; middle layers compose parts and patterns; deep layers focus on semantically meaningful objects and regions.

DINO-trained ViTs are particularly interpretable: their CLS attention maps segment objects without ever seeing segmentation annotations. This suggests self-supervised ViTs learn object-centric representations-a property that supervised ViTs also exhibit but less dramatically.

Comparing attention across heads in the same layer shows specialization: one head may track horizontal edges, another focuses on object centers, another attends globally. This multi-head decomposition mirrors CNN feature channel specialization but with explicit spatial attention patterns.

Understanding what ViT sees helps diagnose model behavior-identifying whether a model focuses on relevant features or spurious background correlations-and builds intuition for when ViT representations suit downstream tasks requiring spatial understanding.

## Key Concepts

- **Layer-wise progression**: Shallow layers → local features; deep layers → semantic object focus.
- **Head specialization**: Different attention heads learn distinct visual patterns within same layer.
- **Object emergence (DINO)**: Self-supervised training produces attention resembling semantic segmentation.
- **Patch-level granularity**: Attention resolution limited by patch size (typically 16×16 pixel regions).
- **Background vs foreground**: Well-trained ViTs attend primarily to discriminative object regions.
- **Failure mode diagnosis**: Spurious attention to watermarks or backgrounds reveals dataset biases.
- **Comparison with human vision**: ViT attention partially aligns with human eye-tracking on salient objects.
- **Feature vs attention**: Hidden state norms and attention weights provide complementary interpretability views.

