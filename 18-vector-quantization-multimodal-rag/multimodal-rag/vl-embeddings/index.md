---
title: VL Embeddings
layout: default
---

# VL Embeddings

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Multimodal RAG](/18-vector-quantization-multimodal-rag/multimodal-rag/) · **VL Embeddings**

---

## Overview

Vision-language (VL) embeddings encode both text and images into a shared vector space where semantically related content across modalities cluster together. Unlike text-only embedders, VL embedding models (CLIP, SigLIP, Nomic Embed Vision, Voyage Multimodal) can represent images, text, or both in the same space, enabling cross-modal retrieval.

In multimodal RAG, VL embeddings power retrieval over document collections containing text, images, charts, and diagrams. A text query can retrieve relevant images, and an image query can find related text passages. VL embedders typically use dual-encoder architectures with separate image and text towers projecting into a common embedding space, trained on image-text pairs.

Choosing a VL embedding model involves trade-offs between embedding dimension, inference speed, multilingual support, and domain specificity. General-purpose models like CLIP work across domains, while domain-fine-tuned models (medical imaging, scientific figures) outperform on specialized content.



## Key Concepts

- **Shared embedding space**: Text and images mapped to the same vector space for cross-modal search
- **Dual-encoder architecture**: Separate image and text encoders projecting into a common dimension
- **CLIP / SigLIP**: Foundational VL embedding models trained on large image-text pair datasets
- **Cross-modal retrieval**: Text query retrieving relevant images, or image query finding related text
- **Nomic Embed Vision / Voyage Multimodal**: Production-oriented multimodal embedding models with API access
- **Embedding dimension trade-offs**: Higher dimensions capture more nuance but increase storage and search cost
- **Domain fine-tuning**: Adapting VL embedders to specialized content for better retrieval
- **Batch embedding pipeline**: Efficiently embedding mixed-modality document collections during index build


