---
title: WordPiece
layout: default
---

# WordPiece

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **WordPiece**

---

## Overview

**WordPiece** is a subword tokenization algorithm developed at Google and used in BERT, DistilBERT, and Electra. Like BPE, it iteratively builds a subword vocabulary, but instead of merging the most frequent pair, it merges the pair that **maximizes the likelihood** of the training data under a unigram language model.

WordPiece uses a `##` prefix to mark continuation subwords (non-initial pieces of a word). For example, "tokenization" might become `["token", "##ization"]`. The leading token has no prefix; subsequent pieces are marked with `##`. This convention makes it easy to reconstruct the original word from its subword tokens.

While functionally similar to BPE, WordPiece tends to produce slightly different segmentations because its merge criterion optimizes language model likelihood rather than raw frequency. In practice, both methods perform comparably for downstream tasks.

## Key Concepts

- **Likelihood-based merging** - Selects merges that maximize training corpus likelihood, not just frequency
- **`##` continuation prefix** - Marks subword pieces that continue a word (non-initial segments)
- **BERT tokenizer** - The canonical WordPiece implementation with 30K vocabulary
- **Greedy longest-match** - At inference, tokenizes by finding the longest matching subword from the start
- **Unigram language model** - Merge scoring uses a simple unigram probability model over subwords
- **Pre-tokenization** - Basic whitespace/punctuation splitting before WordPiece segmentation
- **Case handling** - BERT uses basic tokenization with lowercasing; cased variants preserve capitalization
- **HuggingFace `BertTokenizer`** - Standard implementation with `tokenize()`, `encode()`, and `decode()` APIs

