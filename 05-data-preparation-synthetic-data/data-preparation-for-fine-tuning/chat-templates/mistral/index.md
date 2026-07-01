---
title: Mistral
layout: default
---

# Mistral

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **Mistral**

---

## Overview

Mistral models use an instruction format derived from Llama 2's `[INST]`/`[/INST]` tags, often combined with `<s>` (BOS) and `</s>` (EOS) tokens. System prompts in Mistral v0.2+ are wrapped in `[INST]` blocks at the beginning of the first user turn or via a dedicated system message in newer tokenizer versions.

The Mistral template is compact and efficient in token count compared to ChatML, which matters when context windows are limited. However, the nesting rules for `[INST]` tags in multi-turn conversations are less intuitive than flat ChatML delimiters.

Mistral 7B v0.3 and Mistral NeMo/Mistral Large families may use updated templates. Always inspect `tokenizer.chat_template` for the specific checkpoint rather than assuming the original v0.1 format.

## Key Concepts

- **[INST] tags** - wrap user messages; `[/INST]` closes before assistant response
- **BOS/EOS** - `<s>` at start; `</s>` terminates sequences
- **System prompt** - embedded in first `[INST]` block or as system role (v0.3+)
- **Multi-turn** - prior turns concatenated inside `[INST]` with `<s>` separators
- **Token efficiency** - fewer special tokens per turn than ChatML
- **Mistral NeMo/Large** - may use different templates; verify per checkpoint
- **Fine-tuning caution** - wrong INST nesting produces garbled multi-turn outputs
- **Transformers support** - `apply_chat_template()` handles rendering for recent versions

