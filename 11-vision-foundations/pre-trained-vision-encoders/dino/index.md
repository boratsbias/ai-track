---
title: DINO
layout: default
---

# DINO

[Home](/) · [Module 11](/11-vision-foundations/) · [Pre-Trained Vision Encoders](/11-vision-foundations/pre-trained-vision-encoders/) · **DINO**

---

## Overview

DINO (Self-Distillation with No Labels) trains Vision Transformers without any human annotations by having a student network match the output of a momentum-updated teacher on differently augmented views of the same image. The teacher is an exponential moving average of student weights-not a pre-trained model-making DINO fully self-supervised from random initialization.

The self-distillation objective forces the model to produce consistent representations across augmentations (crops, color jitter, blur) of the same image while distinguishing different images. A centering and sharpening trick on teacher outputs prevents collapse-where all images map to identical embeddings.

DINO ViTs produce remarkably semantic attention maps without any labels: CLS token attention highlights object boundaries and parts. The learned features transfer strongly to downstream tasks via linear probing or fine-tuning, outperforming previous self-supervised methods on ImageNet classification.

DINO established self-distillation as a powerful ViT pre-training paradigm and directly led to DINOv2, which scaled the approach to larger datasets and model sizes for foundation-quality vision encoders.

## Key Concepts

- **Self-distillation**: Student matches momentum teacher outputs-no external labels or pre-trained teacher.
- **Multi-crop augmentation**: Student sees local crops; teacher sees global view of same image.
- **Momentum encoder**: Teacher weights = EMA of student weights, updated slowly for stable targets.
- **Collapse prevention**: Centering and sharpening on teacher outputs avoid trivial constant solutions.
- **Emergent segmentation**: DINO attention maps highlight objects without segmentation labels.
- **CLS token focus**: Self-supervised signal primarily trains the classification token representation.
- **ViT-specific**: Designed for and most effective with Vision Transformer architectures.
- **DINOv2 successor**: Scaled to 142M–1.1B images producing general-purpose vision foundation encoders.

