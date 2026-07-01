---
title: SentencePiece
layout: default
---

# SentencePiece

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **SentencePiece**

---

## Overview

**SentencePiece** is a language-independent tokenization framework developed by Google that treats the input as a raw stream of Unicode characters-no pre-tokenization or language-specific rules required. It implements both **BPE** and **Unigram Language Model** subword algorithms behind a unified API, and is used by LLaMA, ALBERT, T5, and many multilingual models.

Unlike GPT-2 BPE or BERT WordPiece, SentencePiece does not split on whitespace first. Instead, it uses a special `▁` (U+2581) character to represent spaces within the token stream. This makes the tokenizer fully reversible: detokenization perfectly reconstructs the original text, including spacing.

SentencePiece supports **byte-level** tokenization via `byte_fallback=True`, where unknown characters are decomposed into UTF-8 bytes. This combination of subword segmentation with byte fallback provides robust handling of any text without OOV tokens.

## Key Concepts

- **Language-independent** - No language-specific pre-tokenization rules; treats input as raw Unicode stream
- **`▁` space marker** - Spaces are encoded as part of the token stream, not used as split delimiters
- **Reversible tokenization** - `decode(encode(text)) == text` exactly; no information lost
- **BPE and Unigram modes** - Supports both subword algorithms via a single framework
- **Byte fallback** - Unknown Unicode characters decompose into UTF-8 byte tokens automatically
- **LLaMA tokenizer** - SentencePiece BPE with 32K vocabulary, used across the LLaMA/Mistral family
- **Model serialization** - Tokenizer saved as a single `.model` file (protobuf format) for easy deployment
- **Normalization** - Optional NFKC normalization and user-defined normalization rules before tokenization

