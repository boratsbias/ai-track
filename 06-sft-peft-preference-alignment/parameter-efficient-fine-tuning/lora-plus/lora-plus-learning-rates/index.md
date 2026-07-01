---
title: LoRA+ Learning Rates
layout: default
---

# LoRA+ Learning Rates

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **LoRA+ Learning Rates**

---

## Overview

LoRA+ learning rate configuration splits the optimizer into parameter groups: matrix A uses the base learning rate η, while matrix B uses η_B = λ·η where λ is typically 16–32. Embedding layer adapters (if present) can use η_E = η_A.

The intuition is that B maps from low-rank space back to the full output dimension and benefits from more aggressive updates, while A's input projection should change more conservatively to preserve pre-trained feature extraction.

In practice, set η_A to your standard fine-tuning learning rate (e.g., 2e-4) and let the framework compute η_B automatically. LoRA+ is compatible with cosine schedulers, warmup, and weight decay applied separately per group.

## Key Concepts

- **η_A (matrix A)** - base learning rate, typically 1e-4 to 3e-4 for LLM SFT
- **η_B (matrix B)** - λ times η_A; λ=16 recommended starting point
- **Lambda λ** - ratio η_B/η_A; tune between 8 and 32 based on task
- **Parameter groups** - PyTorch optimizer groups with per-group learning rates
- **Scheduler compatibility** - cosine/warmup schedulers apply to all groups proportionally
- **Weight decay** - typically applied only to B matrices or disabled for adapters
- **Embedding adapters** - if LoRA applied to embeddings, use η_A for those too
- **Tuning tip** - fix λ=16 first; tune η_A with standard LR search

