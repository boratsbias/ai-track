---
title: What Breaks Without Loss Masking
layout: default
---

# What Breaks Without Loss Masking

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **What Breaks Without Loss Masking**

---

## Overview

Training without loss masking causes several subtle but serious failures. The model learns to predict user message tokens, leading to outputs that start by restating or completing the user's question rather than answering it. Loss curves may look healthy while quality regresses.

Another failure mode is template leakage: the model memorizes special tokens and role headers from the prompt portion because those tokens receive gradient updates. At inference, generations may include spurious `[INST]`, `<|im_start|>`, or `### Instruction:` fragments.

Benchmark scores can drop despite lower perplexity, because perplexity averaged over all tokens is dominated by easy-to-predict prompt tokens. Always evaluate with masking-aware metrics and qualitative generation tests.

## Key Concepts

- **Prompt completion** - model finishes user sentences instead of responding
- **Template leakage** - special tokens and headers appear in generated text
- **Misleading loss** - lower loss driven by easy prompt token prediction
- **Role confusion** - model generates text in user voice or mixes roles
- **Benchmark regression** - instruction-following scores drop despite training loss decrease
- **Long prompt sensitivity** - longer prompts dilute completion gradient signal further
- **Debugging tip** - generate without chat template to expose formatting issues
- **Fix** - enable completion-only loss in your training framework's data collator

