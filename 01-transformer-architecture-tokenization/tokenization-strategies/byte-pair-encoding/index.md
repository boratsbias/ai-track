---
title: Byte Pair Encoding (BPE)
layout: default
---

# Byte Pair Encoding (BPE)

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **Byte Pair Encoding (BPE)**

---

## Overview

**Byte Pair Encoding (BPE)** is a compression algorithm adapted for NLP tokenization by Sennrich et al. (2016). It starts with a vocabulary of individual characters (or bytes) and iteratively merges the most frequently co-occurring pair into a new token. After thousands of merge operations, common words and morphemes become single tokens while rare words decompose into subword pieces.

The algorithm is simple and deterministic: count all adjacent token pairs in the corpus, merge the most frequent pair, repeat until the desired vocabulary size is reached. The resulting merge rules are saved and applied identically at training and inference time. GPT-2, RoBERTa, and LLaMA all use BPE variants.

BPE has no built-in linguistic awareness-it purely follows frequency statistics. This is both a strength (language-agnostic, data-driven) and a weakness (may split morphologically meaningful units if they are rare in the training corpus).

## Key Concepts

- **Iterative merging** - Start with characters/bytes; repeatedly merge the most frequent adjacent pair
- **Merge rules** - Ordered list of merge operations saved as the tokenizer vocabulary
- **Vocabulary size** - Controlled by number of merge operations; typical range 32K–128K tokens
- **Deterministic** - Same text always tokenizes identically given the same merge table
- **Frequency-driven** - No linguistic rules; purely statistical based on corpus co-occurrence counts
- **GPT-2 BPE** - Byte-level BPE with 50K merges on top of 256 byte tokens
- **Pre-tokenization** - Text is split on whitespace/regex before BPE; merge rules apply within segments
- **Continued word suffix** - GPT-style BPE uses `Ġ` (space marker) to indicate word-initial subwords

## Interview Questions

**Q: How does Byte Pair Encoding work?**
A: BPE starts with a vocabulary of individual characters or bytes and iteratively merges the most frequently co-occurring adjacent pair into a new token. After thousands of merges, common words become single tokens while rare words decompose into subword pieces. The merge rules are saved and applied identically at training and inference time, making tokenization deterministic.

**Q: What are the tradeoffs of BPE compared to word-level or character-level tokenization?**
A: Word-level tokenization creates huge vocabularies and can't handle out-of-vocabulary words. Character-level gives tiny vocabularies but very long sequences. BPE balances both—common words are efficient single tokens, rare words still decompose into known subwords. The downside is no linguistic awareness; it purely follows frequency, so morphologically meaningful units may split if they're rare in the training corpus.

**Q: Why do GPT-style models use byte-level BPE?**
A: Starting from 256 byte tokens makes the tokenizer universal across languages and scripts without a separate character vocabulary. Byte-level BPE handles any Unicode text, avoids unknown tokens entirely, and the merge rules build up common patterns from raw bytes. GPT-2 uses 50K merges on top of 256 byte tokens for this reason.

**Q: How does vocabulary size affect model performance and cost?**
A: Larger vocabularies mean shorter sequences (fewer tokens per text) but bigger embedding and output layers. Typical range is 32K–128K tokens. Too small and sequences get long, increasing compute. Too large and the embedding matrix becomes a significant fraction of model parameters. The choice is tuned based on corpus language coverage and compute budget.

