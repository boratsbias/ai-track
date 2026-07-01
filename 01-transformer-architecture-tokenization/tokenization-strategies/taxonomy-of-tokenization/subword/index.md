---
title: Subword
layout: default
---

# Subword

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **Subword**

---

## Overview

Subword tokenization splits words into smaller meaningful units that balance vocabulary size and sequence length. Common words remain whole tokens while rare or compound words decompose into frequent pieces. For example, "unhappiness" might become `["un", "happiness"]` or `["un", "happy", "ness"]`, allowing the model to generalize morphological patterns.

The core insight is that **character sequences follow a power-law distribution**-a small set of subword units covers most text. By iteratively merging the most frequent character pairs (BPE) or selecting merges that maximize language model likelihood (WordPiece), subword vocabularies of 30K–100K tokens handle virtually all text in a language.

Subword tokenization is the dominant approach in modern NLP. GPT, BERT, LLaMA, and virtually all production LLMs use subword methods, primarily BPE or SentencePiece variants.

## Key Concepts

- **Intermediate granularity** - Between word-level (too large vocab) and character-level (too long sequences)
- **Morphological decomposition** - Prefixes, suffixes, and roots become reusable subword units
- **Open vocabulary** - Any word can be represented as a combination of known subword pieces
- **Merge operations** - Subword vocabularies are built by iteratively merging frequent token pairs
- **Vocabulary size** - Typically 32K–128K tokens; tunable hyperparameter affecting compression vs. expressiveness
- **BPE vs WordPiece vs Unigram** - Different algorithms for selecting which merges to add to the vocabulary
- **Shared subwords across languages** - Multilingual models benefit from subwords common across language families
- **Token healing** - Some decoders rejoin subword pieces that were split across token boundaries

