---
title: Image as a Sequence of Patches
layout: default
---

# Image as a Sequence of Patches

[Home](/) · [Module 11](/11-vision-foundations/) · [From CNN to ViT Architecture](/11-vision-foundations/from-cnn-to-vit/) · **Image as a Sequence of Patches**

---

## Overview

Treating an image as a sequence of patches is the foundational re-framing that enables Vision Transformers (ViTs) to apply transformer architectures-originally designed for text-to computer vision. Instead of processing pixels through convolutional filters, ViT splits an image into fixed-size patches (e.g., 16×16 pixels), linearly embeds each patch into a vector, and treats the resulting sequence like a sentence of word tokens.

This approach discards the spatial hierarchy that CNNs build through stacked convolutions and pooling. Every patch token can attend to every other patch from the first transformer layer, providing global receptive field immediately rather than after many layers of local processing.

The patch sequence model trades CNN inductive biases (locality, translation equivariance) for flexibility and scalability. With sufficient data and compute, ViTs match or exceed CNN performance; with limited data, the missing inductive biases hurt unless augmented by pre-training or hybrid designs.

Patch size controls the sequence length-resolution tradeoff: smaller patches yield longer sequences and finer spatial detail but quadratically increase attention cost.

## Key Concepts

- **Non-overlapping patches**: Image divided into grid of equal-sized rectangular regions (typically 16×16).
- **Sequence analogy**: Patch embeddings form a token sequence analogous to text word embeddings.
- **Global attention from layer 1**: Every patch attends to all others-unlike CNN's growing receptive field.
- **Lost spatial inductive bias**: No built-in translation equivariance or locality preference unlike convolutions.
- **Patch size tradeoff**: Smaller patches → longer sequences → higher compute but finer spatial resolution.
- **Flatten-and-embed**: Each patch's pixels are flattened and projected to model hidden dimension.
- **Fixed resolution training**: Standard ViT trains at fixed input resolution; flexible resolution requires adaptation.
- **Hybrid approaches**: Some models combine convolutional stem with patch tokens for partial inductive bias.

