---
title: Byte level
layout: default
---

# Byte level

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Tokenization Strategies](/01-transformer-architecture-tokenization/tokenization-strategies/) · **Byte level**

---

## Overview

Byte-level tokenization operates on raw **UTF-8 bytes** rather than Unicode characters. Since any text is a sequence of bytes (256 possible values), the base vocabulary is fixed at 256 byte tokens plus a small set of special tokens. GPT-2 pioneered this approach, and it has become standard in modern LLMs (GPT-3/4, LLaMA, Mistral).

The key advantage is **universality**: byte-level models handle any language, emoji, code, or binary data without language-specific preprocessing or character-set decisions. There are no out-of-vocabulary tokens-any input can be byte-encoded. BPE merges are then applied on top of the byte vocabulary to create efficient multi-byte tokens for common patterns.

The main downside is that non-ASCII text (CJK, Arabic, etc.) consumes more tokens per character since UTF-8 uses multiple bytes per character. However, BPE merges quickly learn common multi-byte patterns, mitigating this overhead in practice.

## Key Concepts

- **256 base tokens** - One token per possible byte value (0–255); vocabulary starts fixed, merges add efficiency
- **UTF-8 encoding** - Text is converted to bytes before tokenization; handles all Unicode seamlessly
- **No OOV ever** - Every possible input string has a valid byte representation
- **Language agnostic** - Same tokenizer works for English, Chinese, Arabic, code, and emoji without modification
- **BPE on bytes** - Byte Pair Encoding merges frequent byte sequences into multi-byte tokens
- **GPT-2 tokenizer** - The reference byte-level BPE implementation used by many subsequent models
- **Multibyte overhead** - Non-ASCII characters use 2–4 bytes each; more tokens than character-level for CJK text
- **Code and structured data** - Byte-level tokenization naturally handles source code, JSON, and markup

