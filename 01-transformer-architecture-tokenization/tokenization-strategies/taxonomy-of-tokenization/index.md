---
title: Taxonomy of Tokenization
layout: default
---

# Taxonomy of Tokenization

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **Taxonomy of Tokenization**

---

## Overview

Tokenization is the process of converting raw text into a sequence of discrete units (tokens) that a model can process. The **granularity** of these units-words, subwords, characters, or bytes-fundamentally shapes model behavior, vocabulary size, sequence length, and cross-lingual capability. No single strategy is optimal for all use cases.

Word-level tokenization is intuitive but suffers from huge vocabularies and poor handling of rare or unseen words. Character-level tokenization has tiny vocabularies but produces very long sequences. **Subword methods** (BPE, WordPiece, SentencePiece) strike the practical balance used by virtually all modern LLMs, splitting rare words into frequent subword pieces while keeping common words intact.

Byte-level tokenization (used by GPT-2 and later models) operates on raw UTF-8 bytes, guaranteeing no out-of-vocabulary tokens and enabling seamless multilingual processing without language-specific preprocessing.

## Key Concepts

- **Token granularity** - The size of atomic units: word > subword > character > byte
- **Vocabulary size tradeoff** - Finer granularity means smaller vocab but longer sequences
- **Out-of-vocabulary (OOV)** - Word-level models fail on unseen words; subword/byte methods avoid this
- **Sequence length impact** - Character/byte tokenization inflates sequence length, increasing compute cost
- **Subword algorithms** - BPE, WordPiece, and SentencePiece merge frequent character pairs into tokens
- **Byte-level BPE** - Operates on bytes rather than Unicode characters; no OOV possible
- **Cross-lingual tokenization** - Byte-level and shared subword vocabs handle multiple languages uniformly
- **Compression ratio** - Average bytes/tokens per word; higher compression means shorter sequences and lower cost

## Subtopics

- [Word level](./word-level/)
- [Subword](./subword/)
- [Character level](./character-level/)
- [Byte level](./byte-level/)

