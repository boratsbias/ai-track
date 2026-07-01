---
title: Supervised Fine-Tuning (SFT)
layout: default
---

# Supervised Fine-Tuning (SFT)

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/)

---

## Overview

Supervised fine-tuning is stage one of every post-training pipeline: the model learns to follow instructions, maintain conversational format, and perform domain tasks from labeled examples. SFT quality directly bounds everything that follows.

This section covers instruction tuning, chat formatting, chain-of-thought fine-tuning, and domain-specific best practices.

## Key Concepts

- Position SFT as the mandatory first stage in post-training pipelines
- Design instruction-tuning datasets with diverse task coverage
- Fine-tune for multi-turn chat with proper role formatting
- Apply chain-of-thought fine-tuning to elicit step-by-step reasoning
- Adapt SFT strategies for domain-specific vocabulary and conventions
- Monitor for overfitting and catastrophic forgetting during SFT
- Evaluate instruction-following quality before proceeding to alignment

## Topics

- [SFT as Stage 1 of every post-training pipeline](./sft-stage-1-post-training/)
- [Instruction tuning](./instruction-tuning/)
- [Chat / conversational fine-tuning](./chat-conversational-fine-tuning/)
- [Chain-of-Thought fine-tuning](./chain-of-thought-fine-tuning/)
- [Domain-specific fine-tuning best practices](./domain-specific-fine-tuning/)
