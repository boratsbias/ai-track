---
title: CLIP
layout: default
---

# CLIP

[Home](/) · [Module 11](/11-vision-foundations/) · [Pre-Trained Vision Encoders](/11-vision-foundations/pre-trained-vision-encoders/) · **CLIP**

---

## Overview

CLIP (Contrastive Language-Image Pre-training), from OpenAI, trains image and text encoders jointly on 400M image-text pairs from the internet. The training objective is contrastive: maximize similarity between matching image-text pairs and minimize similarity between non-matching pairs in a shared embedding space. No class labels are needed-supervision comes from natural language descriptions paired with images.

The dual-encoder architecture produces separate image and text towers mapping inputs to the same dimensional embedding space. At inference, cosine similarity between image and text embeddings measures alignment-enabling zero-shot classification by comparing an image to text prompts like "a photo of a dog" without task-specific training.

CLIP's image encoder (ViT or ResNet) became a foundational vision backbone for downstream tasks and VLMs. Its representations capture semantic visual concepts aligned with language, making CLIP features especially valuable for multimodal applications, image retrieval, and as the vision component in systems like LLaVA.

Limitations include weak fine-grained spatial understanding (optimized for global alignment) and training data biases from web-scale image-text pairs.

## Key Concepts

- **Dual encoders**: Separate image and text towers project to shared embedding dimension.
- **Contrastive loss**: InfoNCE loss pulls matching pairs together, pushes non-matches apart in batch.
- **400M image-text pairs**: Web-scale training data provides diverse visual-linguistic supervision.
- **Zero-shot classification**: Compare image embedding to text prompt embeddings without fine-tuning.
- **ViT and ResNet variants**: Image encoder available in multiple scales (ViT-B/32 through ViT-L/14).
- **Shared embedding space**: Cosine similarity in joint space measures image-text alignment.
- **VLM foundation**: CLIP vision encoder widely reused as frozen backbone in visual language models.
- **Global representation bias**: Optimized for image-level semantics, not dense spatial features.

## Subtopics

- [Contrastive Language-Image Pre-training](./contrastive-language-image/)

