---
title: Decoder-Only Transformers
layout: default
---

# Decoder-Only Transformers

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Decoder-Only Transformers**

---

## Overview

Decoder-only transformers use **causal (masked) self-attention** to model the probability of the next token given all previous tokens. This autoregressive design makes them natural text generators-the same architecture handles pretraining and inference with no structural changes. GPT, LLaMA, Mistral, and virtually all modern LLMs are decoder-only.

Each layer applies masked multi-head self-attention followed by a feed-forward network, with residual connections and layer normalization. There is no encoder or cross-attention; the model learns everything from a single stream of tokens. Pretraining uses **Causal Language Modeling (CLM)**: predict each token from its predecessors.

Decoder-only models dominate the LLM landscape because a single architecture supports pretraining, fine-tuning, instruction tuning, and inference. Their simplicity-no separate encoder-also makes them easier to scale and optimize for production serving.

## Key Concepts

- **Causal self-attention** - Each token attends only to previous tokens via upper-triangular mask
- **Autoregressive generation** - Output is produced one token at a time, each conditioned on all prior tokens
- **CLM objective** - Pretraining maximizes log-likelihood of each token given its prefix
- **GPT family** - The foundational decoder-only line: GPT-2, GPT-3, GPT-4, and open-weight variants
- **No encoder needed** - Single stack handles both understanding and generation tasks via prompting
- **KV cache** - Past key/value pairs are cached during inference to avoid redundant computation
- **Scaling laws** - Decoder-only models show predictable performance improvements with more parameters and data
- **Instruction tuning** - Same architecture fine-tuned on instruction-response pairs for chat capabilities

