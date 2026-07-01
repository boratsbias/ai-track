---
title: LoRA Alpha
layout: default
---

# LoRA Alpha

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **LoRA Alpha**

---

## Overview

LoRA alpha (α) is a scaling hyperparameter applied as α/r to the adapter output before adding it to the frozen base weight output. It controls the magnitude of the low-rank update relative to the pre-trained weights, effectively acting as a learning rate multiplier for the adapter.

Common convention sets α = 2×r (e.g., r=16, α=32), which gives an effective scale of 2. Some practitioners use α = r (scale of 1) or higher values for stronger adaptation. Alpha does not change the number of trainable parameters-only the magnitude of their effect.

When merging adapters for deployment, the α/r factor is baked into the merged weights. Tune alpha alongside learning rate during hyperparameter search.

## Key Concepts

- **Scaling formula** - adapter contribution scaled by α/r before addition to W₀x
- **Default convention** - α = 2r gives effective scale of 2.0
- **Learning rate interaction** - higher α amplifies adapter gradients
- **Not a parameter count** - alpha affects magnitude, not number of trainable weights
- **Merge behavior** - W' = W₀ + (α/r)BA incorporates scale into merged weights
- **Tuning strategy** - fix α=2r initially; tune learning rate first, then alpha
- **Stability** - very high α/r can destabilize training early in fine-tuning
- **Framework defaults** - PEFT library default α=8 with r=8; adjust together

