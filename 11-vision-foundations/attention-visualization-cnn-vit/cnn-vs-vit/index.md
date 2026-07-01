---
title: CNN vs ViT
layout: default
---

# CNN vs ViT

[Home](/) · [Module 11](/11-vision-foundations/) · [Attention Visualization & CNN vs ViT Tradeoffs](/11-vision-foundations/attention-visualization-cnn-vit/) · **CNN vs ViT**

---

## Overview

CNN vs ViT comparisons span architecture, inductive bias, data requirements, compute profile, and downstream suitability-not simply "old vs new." CNNs (ResNet, EfficientNet, ConvNeXt) remain strong choices for edge deployment, small datasets, and tasks needing efficient local feature extraction. ViTs dominate large-scale pre-training, multimodal systems, and research benchmarks.

CNNs process images through hierarchical local operations: early layers detect edges and textures, deeper layers compose parts and objects. ViTs treat all patches equally from the first layer, building global context through attention. This produces fundamentally different feature maps and failure modes.

Compute profiles differ: CNNs have linear cost in resolution; standard ViT attention is quadratic in patch count. Efficient CNN variants (MobileNet, EfficientNet) target mobile; efficient ViT variants (Swin, DeiT) address the same need with different tradeoffs.

Modern practice often combines both: ConvNeXt modernizes CNN design with transformer-inspired choices; hybrid models use conv stems before ViT encoders. The comparison is best understood as complementary tools in a vision toolkit.

## Key Concepts

- **Receptive field growth**: CNNs build global context gradually; ViTs have global context from layer 1.
- **Parameter efficiency**: CNNs achieve strong performance with fewer parameters on small datasets.
- **Attention cost**: ViT self-attention scales O(n²) with patch count; convolutions scale linearly.
- **Pre-training dependence**: ViTs require large pre-training; CNNs work well with ImageNet-only training.
- **Multimodal integration**: ViTs share architecture with language models-natural for CLIP and VLMs.
- **Feature map structure**: CNNs produce spatially structured feature maps; ViT patch tokens serve similar role.
- **ConvNeXt convergence**: Modern CNNs adopt transformer design choices, narrowing the gap.
- **Task-dependent choice**: Detection/segmentation historically favored CNNs; ViT backbones now competitive everywhere.

## Subtopics

- [Inductive Bias and the Core Tradeoff](./inductive-bias-tradeoff/)

