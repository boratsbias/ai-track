---
title: Cross-attention
layout: default
---

# Cross-attention

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Cross-attention**

---

## Overview

Cross-attention (also called **encoder-decoder attention**) allows one sequence to attend to another. In the original Transformer, decoder queries attend to encoder keys and values, enabling the decoder to reference the input when generating output. The query comes from the decoder; keys and values come from the encoder.

Unlike self-attention where Q, K, V all derive from the same sequence, cross-attention creates a bridge between two representations. This is essential for tasks where input and output are different sequences-translation, summarization, or any conditional generation task.

Cross-attention also appears in multimodal models (e.g., vision-language models) where text queries attend to image patch embeddings. In diffusion transformers and some retrieval-augmented architectures, cross-attention connects generated content to external context or retrieved documents.

## Key Concepts

- **Q from decoder, K/V from encoder** - Queries originate in the generating sequence; keys/values come from the input
- **Conditional generation** - Enables output to be grounded in and conditioned on a separate input representation
- **Machine translation** - Classic use case: decoder attends to source-language encoder states when producing target
- **Multimodal cross-attention** - Text queries attend to visual features in vision-language models like Flamingo
- **No causal mask on encoder side** - Encoder representations are fully visible; decoder side may still be masked
- **Per-layer cross-attention** - Each decoder layer has its own cross-attention sublayer with separate weights
- **Retrieval-augmented generation** - Cross-attention to retrieved document embeddings grounds generation in facts
- **Absence in decoder-only LLMs** - Pure decoder-only models lack cross-attention; conditioning is done via prompt concatenation

