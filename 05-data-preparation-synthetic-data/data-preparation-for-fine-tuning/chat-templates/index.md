---
title: Chat templates
layout: default
---

# Chat templates

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **Chat templates**

---

## Overview

Chat templates are Jinja2-based string formatters that convert structured message lists into the exact token sequence a model saw during pre-training and fine-tuning. Every major model family-Llama 3, Mistral, ChatML-defines its own delimiter tokens, role headers, and generation prompts.

Using the wrong template is one of the most damaging and easily overlooked bugs in fine-tuning. The model may still train and loss will decrease, but inference quality collapses because token boundaries and special tokens no longer align with learned distributions.

Hugging Face stores templates in `tokenizer.chat_template` and provides `apply_chat_template()` to render messages consistently across training and inference. Always verify rendered output before launching long training runs.

## Key Concepts

- **Jinja2 templates** - embedded in tokenizer config; define role delimiters and EOS behavior
- **apply_chat_template()** - Hugging Face API for consistent rendering
- **add_generation_prompt** - appends tokens signaling the model to begin generating
- **Special tokens** - `<|im_start|>`, `[INST]`, `<|eot_id|>` vary by model family
- **Training/inference parity** - same template and flags in both phases
- **Custom templates** - required when fine-tuning base models without existing templates
- **Tokenization interaction** - template string is tokenized as a whole, affecting BPE splits
- **Debugging** - print rendered strings and decode token IDs to verify correctness

## Subtopics

- [ChatML](./chatml/)
- [LLaMA-3](./llama-3/)
- [Mistral](./mistral/)

