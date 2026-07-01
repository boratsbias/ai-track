---
title: Positional Encoding
layout: default
---

# Positional Encoding

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Positional Encoding**

---

## Overview

Transformers have no inherent notion of sequence order-self-attention is **permutation equivariant**. Positional encoding injects information about token position so the model can distinguish "the cat sat" from "sat the cat." The original Transformer paper used fixed sinusoidal encodings; modern LLMs predominantly use **learned absolute embeddings** or **rotary positional embeddings (RoPE)**.

Sinusoidal encodings use sine and cosine functions at different frequencies to create unique position vectors. Learned embeddings simply add a trainable vector per position (limited by max sequence length). RoPE encodes position by rotating Q and K vectors in complex space, enabling better extrapolation to longer sequences than seen during training.

The choice of positional encoding significantly affects a model's ability to handle long contexts. RoPE has become the de facto standard in modern LLMs (LLaMA, Mistral, Qwen) because it generalizes well beyond the training context length when combined with techniques like NTK-aware scaling.

## Key Concepts

- **Permutation equivariance** - Without position info, shuffling tokens produces equivalently shuffled outputs
- **Sinusoidal encoding** - Fixed, non-learned functions of position using sin/cos at varying wavelengths
- **Learned positional embeddings** - Trainable vectors added to token embeddings, one per position index
- **RoPE (Rotary Position Embedding)** - Encodes relative position via rotation of Q/K vectors; used in most modern LLMs
- **Absolute vs relative** - Absolute encodings tag each position; relative encodings capture distance between positions
- **ALiBi** - Attention Linear Biases add position-dependent penalties to attention scores without explicit embeddings
- **Extrapolation** - Ability to handle sequences longer than training max length; RoPE and ALiBi excel here
- **Max sequence length** - Learned embeddings are capped at `max_position_embeddings`; RoPE can extend via scaling

