---
title: "Module 01: Transformer Architecture & Tokenization Foundations"
layout: default
---

# Module 01: Transformer Architecture & Tokenization Foundations

[Home](/) · **Module 01**

---

## Overview

Transformers are the architectural backbone of modern language models, and tokenization is the first step that determines how raw text becomes model input. This module builds intuition from first principles: how attention replaces recurrence, how encoder-only, decoder-only, and encoder–decoder variants differ, and why subword tokenization dominates production systems.

Understanding these foundations is essential before fine-tuning, optimizing inference, or building RAG pipelines. Every downstream technique-KV caching, LoRA, prompt engineering-assumes you know what embeddings, self-attention, and token boundaries actually mean.

## Key Concepts

- Explain how discrete tokens map to continuous embedding vectors
- Derive the scaled dot-product attention mechanism and its role in context mixing
- Compare self-attention, multi-head attention, and masked variants for autoregressive decoding
- Describe positional encoding and why order information matters without recurrence
- Contrast encoder-only, decoder-only, and encoder–decoder transformer architectures
- Evaluate BPE, WordPiece, and SentencePiece tradeoffs for vocabulary design
- Connect tokenization choices to model efficiency, OOV handling, and multilingual support

## Sections

- [Transformer Core Mechanics](./transformer-core-mechanics/)
- [Tokenization Strategies](./tokenization-strategies/)
