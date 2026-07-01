---
title: AdaLoRA
layout: default
---

# AdaLoRA

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **AdaLoRA**

---

## Overview

AdaLoRA (Adaptive LoRA) dynamically allocates rank budget across layers and modules during training rather than using a fixed rank everywhere. It prunes less important singular values in the low-rank decomposition and redistributes rank to layers where adaptation is most needed.

AdaLoRA parameterizes updates using SVD-style decomposition (P, Λ, Q) and applies importance scoring to singular values. Low-importance components are zeroed out during training, effectively reducing rank where the model needs less adaptation.

This is useful when you want to maximize quality within a fixed parameter budget, letting the model decide which layers need more capacity rather than manually tuning per-layer ranks.

## Key Concepts

- **Adaptive rank allocation** - dynamically distributes rank budget across layers
- **SVD parameterization** - updates via P·Λ·Q instead of standard B·A
- **Importance scoring** - singular value importance measured during training
- **Rank pruning** - low-importance components zeroed out progressively
- **Budget constraint** - total trainable parameters capped; model allocates internally
- **vs fixed LoRA** - better quality at same parameter budget on many tasks
- **PEFT support** - `PeftType.ADALORA` with target rank and total step config
- **Use case** - when parameter budget is fixed and layer importance is unknown

## Subtopics

- [AdaLoRA Adaptive Rank](./adalora-adaptive-rank/)

