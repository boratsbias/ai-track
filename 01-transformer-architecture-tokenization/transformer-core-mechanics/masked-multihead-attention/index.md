---
title: Masked Multihead Attention
layout: default
---

# Masked Multihead Attention

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Masked Multihead Attention**

---

## Overview

Masked multi-head attention is the variant used in **decoder blocks** of transformer models. It combines multi-head attention with a **causal mask** that prevents each token from attending to future positions in the sequence. This ensures the model cannot "cheat" by peeking at answers during autoregressive training.

The causal mask is an upper-triangular matrix of `-∞` values applied to attention scores before softmax. Positions that are masked receive zero attention weight, so token `i` can only attend to tokens at positions `≤ i`. During inference, this property enables efficient **KV caching** since past keys and values never need recomputation.

Masked multi-head attention appears in both the self-attention sublayer of decoder blocks and, in encoder-decoder models, is also used in cross-attention where the mask prevents the decoder from seeing future target tokens during training.

## Key Concepts

- **Causal mask** - Upper-triangular `-∞` mask ensuring autoregressive property: no future token leakage
- **Autoregressive training** - Model predicts token `t` using only tokens `1..t-1`, matching inference behavior
- **Teacher forcing** - During training, ground-truth previous tokens are fed as input rather than model predictions
- **KV cache compatibility** - Causal structure allows caching past K/V pairs during incremental decoding
- **Look-ahead bias prevention** - Without masking, the model would learn to copy future tokens rather than predict them
- **Decoder-only LLMs** - GPT, LLaMA, and similar models use masked multi-head attention exclusively
- **Cross-attention masking** - In seq2seq, target-side padding masks prevent attending to padded positions
- **Bidirectional vs causal** - Encoders use unmasked attention; decoders use masked attention

