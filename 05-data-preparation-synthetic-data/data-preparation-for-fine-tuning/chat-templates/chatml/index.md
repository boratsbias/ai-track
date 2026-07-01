---
title: ChatML
layout: default
---

# ChatML

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **ChatML**

---

## Overview

ChatML (Chat Markup Language) is a widely adopted format that wraps each message in `<|im_start|>{role}\n{content}` delimiters. It originated with OpenAI's chat models and is used by many open-source models and training frameworks as a neutral, model-agnostic convention.

ChatML's explicit role markers make loss masking straightforward: tokens between `<|im_start|>assistant` and `` receive gradients; all other tokens are masked. The format supports system, user, assistant, and tool roles in a flat sequential structure.

Because ChatML is simple and well-documented, it is often the default template in TRL, Axolotl, and synthetic data pipelines. When fine-tuning a model that was not pre-trained with ChatML tokens, you must add the special tokens to the vocabulary first.

## Key Concepts

- **Delimiter tokens** - `<|im_start|>` opens a message; `` closes it
- **Role line** - role name immediately after im_start, followed by newline and content
- **System prompt** - first message with role `system` sets global behavior
- **Loss masking** - mask all non-assistant message tokens during SFT
- **Token addition** - register im_start/im_end as special tokens if absent from vocab
- **Tool role extension** - `tool` role for function call results in agent fine-tuning
- **Compatibility** - works with Mistral, Qwen, and many community fine-tunes
- **Generation prompt** - append `<|im_start|>assistant\n` to trigger completion

