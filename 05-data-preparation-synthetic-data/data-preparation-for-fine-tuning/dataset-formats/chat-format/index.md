---
title: Chat format
layout: default
---

# Chat format

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **Chat format**

---

## Overview

Chat-format datasets represent conversations as ordered lists of messages, each tagged with a role such as `system`, `user`, `assistant`, or `tool`. This mirrors how production chat APIs structure requests and is the standard for modern decoder-only LLM fine-tuning.

Multi-turn chat data enables the model to learn context tracking, follow-up clarification, and role-consistent behavior. Training frameworks render these message lists into a single token sequence using a model-specific chat template, then apply loss masking so the model learns to predict assistant turns only.

Chat format is essential for agentic workflows, function calling, and any application where the model must maintain state across turns. Poorly structured chat data-wrong role ordering, missing system prompts, or assistant messages in user slots-directly degrades model behavior.

## Key Concepts

- **Message roles** - system sets behavior; user provides input; assistant generates output
- **Turn ordering** - strict alternation prevents template rendering errors
- **Chat templates** - Jinja2 templates convert messages to token strings per model family
- **Loss on assistant tokens** - mask system and user tokens from the cross-entropy loss
- **Tool/function messages** - special roles for API call results in agent datasets
- **ShareGPT structure** - `conversations` array with `from`/`value` or `role`/`content` keys
- **Truncation strategy** - drop oldest turns or summarize when exceeding context window
- **Inference parity** - training template must match production chat template exactly

