---
title: Self-Supervised Vision
layout: default
---

# Self-Supervised Vision

[Home](/) · [Module 11](/11-vision-foundations/) · [Pre-Trained Vision Encoders](/11-vision-foundations/pre-trained-vision-encoders/) · **Self-Supervised Vision**

---

## Overview

Self-supervised vision learning trains models to understand images without human-provided labels, instead defining pretext tasks from the data itself. The goal is learning general visual representations-edges, textures, objects, spatial relationships-that transfer to downstream tasks via fine-tuning or linear probing, reducing dependence on expensive annotation.

Major paradigms include contrastive learning (SimCLR, MoCo-pull augmented views of same image together), masked image modeling (MAE-predict masked patch pixels or tokens), and self-distillation (DINO-student matches teacher on augmented views). Each defines what "supervision" means without human labels.

Self-supervised methods became essential for ViT pre-training because transformers lack CNN inductive biases and need more training signal. DINO and DINOv2 demonstrate that self-supervised ViTs match supervised encoders; MAE shows masked prediction scales efficiently to large models.

The field converged on self-supervised pre-training followed by task-specific fine-tuning as the standard vision pipeline-mirroring the BERT-pretrain-then-finetune paradigm in NLP.

## Key Concepts

- **No human labels**: Supervision signal derived from image structure, augmentations, or masking.
- **Contrastive learning**: Similar augmented views pulled together, different images pushed apart.
- **Masked image modeling (MAE)**: Predict masked patches from visible context-efficient at scale.
- **Self-distillation (DINO)**: Student-teacher framework where teacher is EMA of student weights.
- **Pretext tasks**: Artificially defined objectives (rotation prediction, jigsaw) that teach visual features.
- **Transfer evaluation**: Linear probing and fine-tuning on labeled benchmarks measure representation quality.
- **ViT synergy**: Self-supervision particularly effective for data-hungry transformer vision models.
- **Foundation encoders**: DINOv2 and MAE produce reusable pre-trained weights for diverse downstream tasks.

