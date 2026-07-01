---
title: Word level
layout: default
---

# Word level

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **Word level**

---

## Overview

Word-level tokenization splits text on whitespace and punctuation boundaries, treating each word as a single token. This is the most intuitive approach-tokens correspond directly to linguistic units humans recognize. Early NLP models (word2vec, GloVe, LSTM language models) used word-level vocabularies.

The fundamental problem is **vocabulary explosion**: English alone has hundreds of thousands of word forms, and morphologically rich languages have millions. Models must maintain an embedding for every word, and any word not in the vocabulary becomes an `<UNK>` token, losing information. Named entities, technical terms, and typos are especially problematic.

Word-level tokenization is rarely used in modern transformer LLMs. It remains useful conceptually as the baseline against which subword and byte-level methods are compared, and in constrained domains with small, closed vocabularies.

## Key Concepts

- **Whitespace splitting** - Simplest tokenization: split on spaces; fails on punctuation attachment ("don't" → "don", "'t")
- **Vocabulary explosion** - Every unique word form requires a separate embedding; vocabs reach 500K+ tokens
- **`<UNK>` token** - Placeholder for out-of-vocabulary words; model cannot distinguish different unknown words
- **Morphological blindness** - "running", "runs", "ran" are unrelated tokens despite shared meaning
- **Fixed vocabulary** - Vocabulary must be defined before training; new words at inference time are lost
- **Short sequences** - One token per word yields the shortest possible sequences (advantage over character-level)
- **Language-specific** - Requires language-specific tokenization rules (Chinese word segmentation, etc.)
- **Historical baseline** - Understanding word-level limitations motivates modern subword approaches

