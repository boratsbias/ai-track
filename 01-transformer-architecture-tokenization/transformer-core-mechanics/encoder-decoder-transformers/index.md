---
title: Encoder–Decoder Transformers
layout: default
---

# Encoder–Decoder Transformers

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Encoder–Decoder Transformers**

---

## Overview

The original Transformer architecture (Vaswani et al., 2017) uses an **encoder-decoder** structure designed for sequence-to-sequence tasks like machine translation. The encoder processes the full input sequence bidirectionally, producing rich contextual representations. The decoder generates the output autoregressively, attending to both previously generated tokens and the encoder's output.

Each encoder layer contains self-attention and a feed-forward network. Each decoder layer adds a third sublayer: **cross-attention**, where decoder queries attend to encoder keys and values. This allows the decoder to "look back" at the input when generating each output token.

Encoder-decoder models remain the standard for tasks requiring explicit input-output mapping: translation, summarization, and structured generation. T5 and BART are prominent examples. However, for open-ended text generation, decoder-only models have largely supplanted them.

## Key Concepts

- **Encoder stack** - Bidirectional self-attention layers that build contextualized input representations
- **Decoder stack** - Causal self-attention + cross-attention + FFN layers for autoregressive output generation
- **Cross-attention** - Decoder queries attend to encoder K/V, linking output generation to input content
- **Seq2seq paradigm** - Input and output are separate sequences; ideal for translation, summarization, QA
- **Teacher forcing** - Training feeds ground-truth output tokens to the decoder for stable gradient flow
- **T5 and BART** - Modern encoder-decoder models that frame all NLP tasks as text-to-text problems
- **Attention flow** - Encoder self-attention → cross-attention → decoder self-attention per decoder layer
- **Inference** - Encoder runs once; decoder generates one token at a time with KV caching

## Interview Questions

**Q: Explain the encoder-decoder architecture and when you'd use it.**
A: The encoder processes the full input bidirectionally into contextualized representations. The decoder generates output autoregressively, using causal self-attention on its own tokens plus cross-attention to encoder K/V. This is ideal for seq2seq tasks like translation, summarization, and structured QA where input and output are distinct sequences. T5 and BART frame all NLP tasks this way.

**Q: What is cross-attention and why does the decoder need it?**
A: Cross-attention lets decoder queries attend to encoder keys and values, linking each generated token back to relevant parts of the input. Without it, the decoder only sees its own previously generated tokens and can't condition on the source. This is what enables a translation model to "look at" the source sentence while producing each output word.

**Q: Why have decoder-only models largely replaced encoder-decoder for open-ended generation?**
A: Decoder-only models with CLM pre-training scale more efficiently and generalize better to diverse open-ended tasks through in-context learning. Encoder-decoder still wins when you need explicit input-output mapping with separate sequences, but for chat and general text generation, a single autoregressive stack with prompt conditioning is simpler and performs comparably.

**Q: How does inference differ between the encoder and decoder stacks?**
A: The encoder runs once over the full input in parallel—no KV cache needed since all tokens are visible. The decoder runs autoregressively, generating one token at a time and caching K/V from previous steps. This asymmetry means encoder compute is a one-time cost while decoder compute grows linearly with output length.

