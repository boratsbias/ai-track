---
title: DINOv2
layout: default
---

# DINOv2

[Home](/) · [Module 11](/11-vision-foundations/) · [Pre-Trained Vision Encoders](/11-vision-foundations/pre-trained-vision-encoders/) · **DINOv2**

---

## Overview

DINOv2 scales self-supervised ViT training to create general-purpose vision foundation encoders competitive with weakly-supervised and supervised alternatives-without using any human-annotated labels during pre-training. Meta AI trained ViT models from Small (21M params) to Giant (1.1B params) on a curated 142M image dataset with DINO's self-distillation objective.

DINOv2 encoders produce high-quality dense features at every patch token-not just CLS-making them excellent for segmentation, depth estimation, and other dense prediction tasks where CLIP's global embeddings fall short. Linear probing and k-NN evaluation show DINOv2 matches or exceeds supervised pre-training on diverse benchmarks.

The models are released as open weights with a permissive license, becoming default vision backbones for research and applications needing strong visual features without language alignment. DINOv2 features integrate into detection pipelines, robotic perception, and as vision encoders where spatial understanding matters more than text alignment.

Training improvements over DINO v1 include better data curation (deduplication, filtering), KoLeo regularization for uniform embedding distribution, and scaling to larger model and data sizes.

## Key Concepts

- **Label-free foundation encoders**: No human annotations used in pre-training-pure self-supervision.
- **142M curated images**: Large-scale dataset with deduplication and quality filtering.
- **Multi-scale release**: ViT-S/B/L/g models from 21M to 1.1B parameters.
- **Dense patch features**: Every patch token carries semantic information-not just CLS embedding.
- **Strong transfer performance**: Competitive with supervised pre-training on classification, segmentation, depth.
- **Open weights**: Publicly available for research and commercial use.
- **KoLeo regularization**: Encourages uniform distribution of embeddings on hypersphere.
- **CLIP complement**: DINOv2 for spatial/dense tasks; CLIP for language-aligned/global tasks.

## Subtopics

- [Self-Supervised Vision](./self-supervised-vision/)

