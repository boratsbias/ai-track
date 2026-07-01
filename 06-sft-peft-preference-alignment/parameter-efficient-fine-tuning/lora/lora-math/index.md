---
title: LoRA Math
layout: default
---

# LoRA Math

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **LoRA Math**

---

## Overview

LoRA's mathematical foundation replaces full weight updates with a low-rank product. Given pre-trained weight W₀ ∈ R^{d×k}, the adapted forward pass computes h = W₀x + (α/r)BAx, where A is initialized with Kaiming uniform and B is initialized to zero so training starts from the pre-trained model.

The rank r bounds the expressiveness of the adaptation: rank 8–64 is typical for LLMs. Higher rank increases capacity but also trainable parameters and overfitting risk. The scaling α/r decouples the magnitude of the update from rank choice.

LoRA can be applied to any linear layer. For attention, adapting Wq, Wk, Wv, and Wo captures most of the task-specific behavior with minimal parameter overhead.

## Key Concepts

- **Forward pass** - h = W₀x + (α/r)·BAx; zero-init B ensures identity start
- **Rank r** - inner dimension of A and B; controls adapter expressiveness
- **Scaling α** - hyperparameter; effective scale is α/r applied to adapter output
- **Initialization** - A ~ Kaiming uniform, B = 0 for stable training start
- **Parameter count** - r(d + k) per layer vs d×k for full fine-tuning
- **Gradient flow** - gradients update A and B; W₀ frozen (no gradient)
- **Merge formula** - W' = W₀ + (α/r)BA for deployment without adapter modules
- **Multi-layer stacking** - independent A,B per targeted linear layer

