---
title: The Visual Encoder
layout: default
---

# The Visual Encoder

[Home](/) · [Module 12](/12-visual-language-models/) · [Visual Language Models](/12-visual-language-models/visual-language-models/) · **The Visual Encoder**

---

## Overview

The visual encoder in a VLM extracts structured feature representations from input images, typically using a pre-trained Vision Transformer. The encoder converts raw pixels into a sequence of patch-level embedding vectors that capture visual content-objects, textures, spatial layout, and semantic concepts learned during pre-training.

Common encoder choices include CLIP ViT (language-aligned global features, strong for semantic understanding), SigLIP ViT (improved CLIP variant with better efficiency), and DINOv2 ViT (strong dense spatial features for fine-grained understanding). The choice affects VLM capabilities: CLIP encoders excel at object recognition aligned with text; DINOv2 encoders excel at spatial reasoning.

Encoders are often frozen during VLM training to preserve pre-trained visual knowledge and reduce compute. The projector must then map frozen features into LLM space without encoder adaptation. Some pipelines unfreeze encoder layers in later training stages for domain-specific fine-tuning.

Patch token count depends on image resolution and patch size: a 336×336 image with 14×14 patches yields 576 visual tokens-significant context consumption in the LLM. Resolution and token count trade off against visual detail and LLM context budget.

## Key Concepts

- **Pre-trained ViT backbone**: Leverages CLIP, SigLIP, or DINOv2 weights rather than training from scratch.
- **Patch feature sequence**: Output is sequence of vectors-one per image patch-not single global embedding.
- **Frozen vs fine-tuned**: Freezing preserves pre-trained features; unfreezing enables domain adaptation.
- **Encoder selection tradeoffs**: CLIP for language alignment; DINOv2 for spatial/dense understanding.
- **Token count impact**: More patches → richer visual detail but more LLM context consumed.
- **Multi-scale features**: Some VLMs extract features from multiple encoder layers for richer representation.
- **Any-resolution handling**: Surya, LLaVA-NeXT tile large images into multiple encoder passes.
- **Compute bottleneck**: Vision encoder forward pass adds latency before LLM generation begins.

