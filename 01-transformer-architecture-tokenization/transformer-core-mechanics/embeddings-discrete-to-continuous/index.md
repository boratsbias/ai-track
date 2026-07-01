---
title: "Embeddings: From Discrete to Continuous Space"
layout: default
---

# Embeddings: From Discrete to Continuous Space

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Embeddings: From Discrete to Continuous Space**

---

## Overview

Transformers operate on continuous vector representations, not raw text. **Token embeddings** map each discrete token ID from a vocabulary to a dense vector in `d_model`-dimensional space. These vectors are learned during training and capture semantic and syntactic relationships-similar tokens end up with nearby representations in embedding space.

The embedding layer is essentially a lookup table of shape `[vocab_size, d_model]`. When a sequence of token IDs enters the model, each ID indexes a row in this table, producing a matrix of shape `[seq_len, d_model]`. This matrix is the input to the first transformer block.

In practice, embedding quality depends heavily on tokenization. A poorly chosen vocabulary leads to excessive token fragmentation, making it harder for the model to learn meaningful representations. Embedding dimensions are typically 768–4096 for modern LLMs, and the embedding table alone can consume gigabytes of memory for large vocabularies.



## Key Concepts

- **Token embedding table** - A learnable matrix `[vocab_size, d_model]` that converts integer token IDs into dense vectors
- **`d_model`** - The hidden dimension shared across embeddings, attention, and feed-forward layers in a transformer
- **Vocabulary size** - Number of unique tokens; larger vocabs reduce sequence length but increase embedding memory
- **Embedding initialization** - Usually random normal or uniform; some models use pretrained embeddings from word2vec or GloVe
- **Positional information** - Embeddings alone carry no order; positional encodings are added separately
- **Weight tying** - Many decoder-only LLMs share weights between input embeddings and the output projection layer, reducing parameters
- **Subword embeddings** - Rare words decompose into subword tokens, each with its own learned vector
- **Embedding norm** - Some architectures apply layer normalization directly after the embedding lookup


