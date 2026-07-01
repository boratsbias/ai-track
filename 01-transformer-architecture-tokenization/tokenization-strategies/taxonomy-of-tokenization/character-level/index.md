---
title: Character level
layout: default
---

# Character level

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **Character level**

---

## Overview

Character-level tokenization treats each individual character as a token. The vocabulary is tiny-typically 100–5000 characters covering the Unicode characters relevant to the training corpus. This eliminates out-of-vocabulary problems entirely since any text can be spelled out character by character.

The tradeoff is **sequence length**: a sentence that might be 20 word tokens becomes 100+ character tokens. This quadratically increases attention compute (O(n²)) and makes it harder for the model to learn long-range dependencies. Early character-level models (CharRNN, CharCNN) demonstrated feasibility but were surpassed by subword approaches.

Character-level tokenization remains relevant for tasks involving noisy text (social media, OCR output), morphologically rich languages, and as a component within subword algorithms that operate on character sequences before merging.

## Key Concepts

- **Minimal vocabulary** - Only characters (plus special tokens) need embeddings; vocab size ~100–5000
- **Zero OOV** - Any string can be represented; no unknown token ever needed
- **Long sequences** - 5–10x longer than word-level; increases memory and compute quadratically
- **Morphological awareness** - Model must learn that "c-a-t" forms a word from raw character patterns
- **Noisy text robustness** - Handles typos, misspellings, and unconventional spellings naturally
- **Unicode handling** - Must decide whether to operate on code points, grapheme clusters, or bytes
- **Building block for subword** - BPE and WordPiece start from character-level representations
- **Practical rarity** - Pure character-level models are uncommon in production; subword methods dominate

