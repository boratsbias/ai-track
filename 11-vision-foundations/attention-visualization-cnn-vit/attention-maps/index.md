---
title: Attention Maps
layout: default
---

# Attention Maps

[Home](/) · [Module 11](/11-vision-foundations/) · [Attention Visualization & CNN vs ViT Tradeoffs](/11-vision-foundations/attention-visualization-cnn-vit/) · **Attention Maps**

---

## Overview

Attention maps visualize where a Vision Transformer "looks" when processing an image by plotting the attention weights from a query token (usually CLS) to all patch tokens. Each patch receives a weight indicating how much the model attends to it; reshaping weights to the patch grid produces a heatmap overlay on the original image.

ViT attention maps often reveal surprisingly semantic focus: even without segmentation labels, models trained with DINO or classification objectives attend to object boundaries, discriminative parts, and relevant background regions. This emergent property helped validate that ViTs learn meaningful visual representations rather than spurious correlations.

Attention visualization differs from CNN activation maps (Grad-CAM, feature visualization). ViT maps come directly from softmax attention weights; CNN maps typically require gradient backpropagation to highlight important regions. Both answer "what does the model focus on?" but through different mechanisms.

Interpretation requires caution: attention weights indicate where information flows, not always causal importance. Multiple heads attend to different patterns-averaging or selecting specific heads changes the visualization significantly.

## Key Concepts

- **Attention weight extraction**: Softmax(QK^T/√d) weights from chosen query token to all key tokens.
- **CLS-to-patch attention**: Most common visualization-where the classification token looks in the image.
- **Heatmap overlay**: Reshape patch attention weights to 2D grid and overlay on original image.
- **Multi-head diversity**: Different attention heads focus on different patterns (shape, color, parts).
- **Emergent object focus**: Self-supervised ViTs (DINO) produce segmentation-like attention without labels.
- **vs Grad-CAM**: CNN interpretability uses gradients; ViT uses direct attention weight inspection.
- **Layer selection**: Early layers attend locally; deeper layers attend to semantically meaningful regions.
- **Interpretation limits**: Attention indicates information flow, not guaranteed causal importance.

## Subtopics

- [What ViT Sees](./what-vit-sees/)

