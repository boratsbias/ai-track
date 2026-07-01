---
title: From CNN to Vision Transformer
layout: default
---

# From CNN to Vision Transformer

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/) · **From CNN to Vision Transformer**

---

## Overview

The transition from CNN to Vision Transformer represents a fundamental shift in computer vision architecture-from decades of convolution-dominated design to attention-based models that treat images as token sequences. This section traces that evolution: why CNNs dominated, what limitations motivated alternatives, and how ViT established transformers as competitive vision backbones.

CNNs (AlexNet, VGG, ResNet, EfficientNet) built inductive biases for images directly into architecture: local connectivity, weight sharing, and translation equivariance made them sample-efficient and effective on ImageNet-scale datasets. They became the default vision backbone for classification, detection, and segmentation.

ViT challenged this dominance by showing that pure transformers-with sufficient pre-training data-match or exceed CNN performance while offering better scalability and natural integration with language models for multimodal tasks. The shift accelerated with CLIP, DINO, and SAM, which use ViT encoders as foundation components.

Understanding this transition equips practitioners to select backbones intelligently: CNNs for data-limited or latency-critical edge tasks; ViTs for large-scale pre-training, multimodal systems, and tasks benefiting from global context.

## Key Concepts

- **CNN dominance era**: ResNet and variants were default vision backbones through ~2020.
- **ViT breakthrough (2020)**: Dosovitskiy et al. showed transformers competitive at scale on image classification.
- **Scale requirement**: ViT needed JFT-300M or ImageNet-21k pre-training to surpass ResNets.
- **Multimodal catalyst**: CLIP and VLMs drove ViT adoption by unifying vision and language encoders.
- **Self-supervised acceleration**: DINO, MAE, BEiT made ViT pre-training effective without full labels.
- **Detection and segmentation**: ViT backbones extended to Mask R-CNN successors and SAM.
- **Coexistence**: CNNs remain relevant for edge deployment; ViTs dominate research and large-scale systems.
- **Foundation model era**: Pre-trained ViT encoders (CLIP, DINOv2) serve as reusable vision components.

## Subtopics

- [The Conceptual Bridge](./conceptual-bridge/)

