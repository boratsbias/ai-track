---
title: The CLS Token
layout: default
---

# The CLS Token

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/) · **The CLS Token**

---

## Overview

The CLS (classification) token is a learnable embedding prepended to the patch token sequence in Vision Transformers, adapted from BERT's [CLS] token. After passing through all transformer encoder layers, the CLS token's final hidden state serves as a global image representation for classification and downstream tasks.

Unlike CNNs that use global average pooling over spatial feature maps, ViTs aggregate information into the CLS token through self-attention: every layer allows the CLS token to attend to all patch tokens, accumulating global context. The CLS token attends to patches; patches also attend to CLS, enabling bidirectional information flow.

For tasks beyond classification-detection, segmentation-the CLS token is less central; patch tokens themselves provide spatially structured representations. In contrastive pre-training (CLIP, DINO), CLS or pooled patch features become the image embedding for alignment with text or self-supervised objectives.

The CLS token has no spatial correspondence to any image region-it is a pure learned aggregator whose role emerges entirely from training.

## Key Concepts

- **Prepended token**: CLS inserted as first token in sequence before patch tokens enter transformer.
- **Global representation**: Final CLS hidden state summarizes entire image for classification head.
- **Attention-based aggregation**: CLS gathers information from all patches via multi-head self-attention.
- **Learnable embedding**: Initialized randomly; role as aggregator learned during training, not predefined.
- **Classification head**: Linear layer on CLS output produces class logits for image classification.
- **Alternative pooling**: Global average pooling over patch tokens can substitute for CLS in some designs.
- **Self-supervised use**: DINO uses CLS output as image-level embedding for contrastive learning.
- **Detection/segmentation**: Patch token outputs used directly; CLS less relevant for dense prediction tasks.

