---
title: Why base models are not useful out of the box
layout: default
---

# Why base models are not useful out of the box

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/) · **Why base models are not useful out of the box**

---

## Overview

Base models are **not directly useful** for most applications because they lack instruction-following behavior, safety guardrails, and conversational formatting. A base model will happily generate harmful content, hallucinate facts, or produce incoherent output when given a question, because it was never trained to distinguish questions from documents to complete.

This is by design, not a flaw. Pre-training optimizes for one objective-predict the next token in any text-which is the most scalable way to inject knowledge and capability. Teaching behavior (helpfulness, harmlessness, honesty) requires a separate training phase with curated instruction data and human preference signals.

For AI engineers, this means you should almost never deploy a base model directly to users. Instead, use post-trained (instruct/chat) variants, or fine-tune the base model on task-specific data. The base model's value lies as a starting checkpoint for customization, not as a finished product.

## Key Concepts

- **No instruction following** - Base models complete text rather than respond to instructions or questions
- **No safety training** - Will generate harmful, biased, or inappropriate content without refusal behavior
- **Prompt sensitivity** - Output quality depends heavily on prompt format; no standardized chat template
- **Hallucination tendency** - Generates plausible-sounding but fabricated content without fact-checking behavior
- **Completion vs response** - "Translate to French: hello" might continue with more English text, not a translation
- **Post-training required** - SFT + RLHF/DPO transforms base model into a usable assistant
- **Research and fine-tuning use** - Base models are valuable for researchers and teams building custom applications
- **Chat template missing** - No `<|user|>`/`<|assistant|>` formatting; must be added during fine-tuning

