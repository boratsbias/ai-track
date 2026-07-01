---
title: Contrastive Language-Image Pre-training
layout: default
---

# Contrastive Language-Image Pre-training

[Home](/) · [Module 11](/11-vision-foundations/) · [Pre-Trained Vision Encoders](/11-vision-foundations/pre-trained-vision-encoders/) · **Contrastive Language-Image Pre-training**

---

## Overview

Contrastive Language-Image Pre-training (CLIP) learns visual representations by predicting which text caption belongs to which image among a batch of candidates. Given a batch of N image-text pairs, CLIP computes an N×N similarity matrix and applies cross-entropy loss so each image matches its correct text and vice versa-symmetric contrastive learning over dual encoders.

The contrastive objective requires no fixed class taxonomy. Any natural language description can serve as supervision: "a golden retriever playing in a park" teaches the model fine-grained visual concepts that fixed ImageNet labels cannot capture. This open-vocabulary property enables zero-shot transfer to arbitrary classification tasks via text prompts.

Batch size critically affects contrastive learning quality-CLIP used batches of 32,768 pairs, requiring significant distributed training infrastructure. Larger batches provide more negative examples, sharpening the contrastive signal. Temperature scaling in the softmax controls distribution sharpness over similarity scores.

CLIP's contrastive framework influenced successors (SigLIP, ALIGN, Florence) and became the dominant paradigm for vision-language alignment pre-training.

## Key Concepts

- **InfoNCE loss**: Noise contrastive estimation over in-batch negatives for image-text matching.
- **Symmetric objective**: Image-to-text and text-to-image cross-entropy losses computed jointly.
- **In-batch negatives**: Other pairs in the batch serve as negative examples-batch size is critical hyperparameter.
- **Temperature parameter**: Scales logits before softmax; learned or fixed, controls contrast sharpness.
- **Open-vocabulary supervision**: Natural language captions replace fixed category labels.
- **Dual encoder independence**: Image and text towers encode separately; similarity computed in embedding space.
- **Zero-shot transfer**: New tasks addressed by crafting text prompts without retraining encoders.
- **Scale requirements**: Effective contrastive learning demands large batches and diverse web-scale data.

