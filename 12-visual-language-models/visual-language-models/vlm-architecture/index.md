---
title: The VLM Architecture
layout: default
---

# The VLM Architecture

[Home](/) · [Module 12](/12-visual-language-models/) · [Visual Language Models](/12-visual-language-models/visual-language-models/) · **The VLM Architecture**

---

## Overview

The standard VLM architecture comprises three components: a visual encoder that processes images into feature representations, an aligner/projector that maps visual features into the language model's embedding space, and a language model backbone that generates text conditioned on both visual and textual tokens.

Images flow through the vision encoder (typically a frozen or lightly fine-tuned ViT) producing a sequence of patch feature vectors. The projector transforms these into tokens compatible with the LLM's input embedding dimension. Visual tokens are prepended to text token embeddings, and the combined sequence passes through the LLM's transformer layers for autoregressive generation.

Training typically freezes the vision encoder initially, trains the projector on image-caption pairs, then jointly fine-tunes with instruction-following data. The LLM may start frozen (training only projector) or co-trained throughout depending on compute budget and desired capability.

This modular three-part design allows swapping components: different vision encoders (CLIP vs SigLIP vs DINOv2), different LLMs (Llama vs Qwen vs Mistral), and different projector architectures (linear, 2-layer MLP, Q-Former)-creating a combinatorial space of VLM variants.

## Key Concepts

- **Three-component stack**: Vision encoder → projector → language model backbone.
- **Visual token injection**: Projected image features become prefix tokens in LLM input sequence.
- **Autoregressive generation**: LLM generates text one token at a time, conditioned on image and prompt tokens.
- **Frozen encoder strategy**: Keep pre-trained vision weights fixed initially to preserve visual features.
- **Projector training**: First training stage aligns vision features to LLM embedding space.
- **Instruction fine-tuning**: Second stage teaches conversational and task-following behavior with image inputs.
- **Component swapping**: Architecture supports mixing vision encoders, projectors, and LLMs modularly.
- **Any-resolution variants**: Some VLMs handle variable image sizes via tiling or dynamic patch processing.

