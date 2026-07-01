---
title: Transformer Core Mechanics
layout: default
---

# Transformer Core Mechanics

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/)

---

## Overview

This section walks through the internal mechanics that make transformers work: embeddings turn tokens into vectors, attention lets each position gather context from others, and architectural variants tailor the stack for classification, generation, or seq2seq tasks.

You will move from the abstract attention formula to concrete building blocks-self-attention, multi-head projections, causal masking, and cross-attention-that appear in every modern LLM and vision-language model.

## Key Concepts

- Map tokens to dense embeddings and understand the role of the embedding matrix
- Implement and interpret scaled dot-product attention scores
- Explain why multi-head attention captures diverse relational patterns in parallel
- Apply causal masking to enforce autoregressive generation constraints
- Use positional encodings to inject sequence order into attention
- Differentiate encoder-only, decoder-only, and encoder–decoder transformer stacks
- Describe cross-attention for conditioning a decoder on encoder representations

## Topics

- [Embeddings: From Discrete to Continuous Space](./embeddings-discrete-to-continuous/)
- [The Attention Mechanism](./attention-mechanism/)
- [Self Attention](./self-attention/)
- [Multihead Attention](./multihead-attention/)
- [Masked Multihead Attention](./masked-multihead-attention/)
- [Positional Encoding](./positional-encoding/)
- [Encoder–Decoder Transformers](./encoder-decoder-transformers/)
- [Encoder-Only Transformers](./encoder-only-transformers/)
- [Decoder-Only Transformers](./decoder-only-transformers/)
- [Cross-attention](./cross-attention/)
