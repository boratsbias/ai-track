---
title: Pre-Trained Vision Encoders
layout: default
---

# Pre-Trained Vision Encoders

[Home](/) · [Module 11](/11-vision-foundations/) · [Pre-Trained Vision Encoders](/11-vision-foundations/pre-trained-vision-encoders/) · **Pre-Trained Vision Encoders**

---

## Overview

Pre-trained vision encoders are neural networks trained on large image datasets-supervised, self-supervised, or multimodal-and released as reusable feature extractors for downstream tasks. Instead of training a vision backbone from scratch on limited task data, practitioners fine-tune or probe a pre-trained encoder that already understands edges, objects, textures, and spatial relationships.

The encoder landscape spans supervised ImageNet models (ResNet, ViT), self-supervised ViTs (DINO, DINOv2, MAE), and multimodal models (CLIP, SigLIP) aligning vision with language. Each pre-training objective produces encoders with different strengths: DINOv2 excels at dense features; CLIP aligns with text for zero-shot classification; supervised ViTs offer strong classification baselines.

Using pre-trained encoders is now standard practice-transfer learning from foundation vision models dominates computer vision pipelines much as pre-trained LLMs dominate NLP. The choice of encoder depends on downstream task: detection needs spatial features, retrieval needs embedding similarity, VLMs need language-aligned representations.

## Key Concepts

- **Transfer learning**: Fine-tune or probe pre-trained weights rather than training from random init.
- **Encoder vs full model**: Encoder produces image features; task-specific heads added for classification, detection, etc.
- **Pre-training objectives**: Supervised labels, self-supervised (DINO), contrastive (CLIP)-each shapes encoder properties.
- **Feature quality**: Strong encoders reduce downstream data and compute requirements dramatically.
- **Frozen vs fine-tuned**: Linear probing (frozen encoder) vs full fine-tuning depending on data and task.
- **ViT dominance**: Modern pre-trained encoders predominantly use Vision Transformer backbones.
- **Open weights**: DINOv2, CLIP, SigLIP available for research and commercial use with license considerations.
- **Embedding space**: Pre-trained encoders map images to vector spaces where similarity reflects semantic similarity.

