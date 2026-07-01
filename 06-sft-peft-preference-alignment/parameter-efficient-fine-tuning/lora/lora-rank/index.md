---
title: LoRA Rank
layout: default
---

# LoRA Rank

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **LoRA Rank**

---

## Overview

LoRA rank (r) is the most impactful hyperparameter, controlling the inner dimension of the low-rank matrices A and B. Higher rank increases the adapter's capacity to represent complex task adaptations but also increases trainable parameters, memory, and overfitting risk.

Common starting points: r=8 for simple tasks, r=16–32 for general instruction tuning, r=64–128 for complex domain adaptation. Rank interacts with alpha: increasing rank without adjusting alpha reduces the per-parameter learning signal.

Empirical studies show diminishing returns beyond r=64 for most instruction-tuning tasks. Start with r=16, evaluate on your benchmark, and increase only if underfitting persists.

## Key Concepts

- **Rank r** - bottleneck dimension between A (r×k) and B (d×r) matrices
- **Typical values** - 8 (light), 16–32 (standard SFT), 64–128 (complex domains)
- **Parameter scaling** - trainable params proportional to r × (d + k) per layer
- **Underfitting signal** - high train loss, poor eval; try increasing rank
- **Overfitting signal** - good train loss, poor eval; try decreasing rank or more data
- **Rank vs alpha** - increase alpha proportionally when increasing rank
- **AdaLoRA alternative** - adaptively allocates rank budget across layers
- **Rule of thumb** - start r=16, alpha=32; double rank only if needed

