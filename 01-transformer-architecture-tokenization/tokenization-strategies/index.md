---
title: Tokenization Strategies
layout: default
---

# Tokenization Strategies

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/)

---

## Overview

Tokenization defines the interface between human-readable text and model computation. Poor tokenization inflates sequence length, wastes context window, and degrades multilingual performance; good tokenization compresses text efficiently while preserving semantic units.

This section covers the taxonomy of tokenization granularity-from characters to subwords-and the three dominant algorithms used in production: BPE, WordPiece, and SentencePiece.

## Key Concepts

- Classify tokenization approaches by granularity: character, subword, and word level
- Explain how Byte Pair Encoding iteratively merges frequent token pairs
- Describe WordPiece's likelihood-based merge strategy used in BERT-family models
- Implement SentencePiece as a language-agnostic, whitespace-robust tokenizer
- Compare vocabulary size tradeoffs against sequence length and compute cost
- Handle out-of-vocabulary tokens via subword decomposition
- Select a tokenization strategy based on language coverage and deployment constraints

## Topics

- [Taxonomy of Tokenization](./taxonomy-of-tokenization/)
- [Byte Pair Encoding (BPE)](./byte-pair-encoding/)
- [WordPiece](./wordpiece/)
- [SentencePiece](./sentencepiece/)
