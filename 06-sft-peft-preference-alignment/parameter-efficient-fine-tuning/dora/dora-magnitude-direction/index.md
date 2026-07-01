---
title: DoRA Magnitude + Direction
layout: default
---

# DoRA Magnitude + Direction

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **DoRA Magnitude + Direction**

---

## Overview

DoRA's core insight is that full fine-tuning updates weight matrices differently along magnitude and direction dimensions. Analysis shows direction changes account for most of the learning, while magnitude adjustments are smaller but non-negligible.

Standard LoRA adds a low-rank product BA directly to W, which implicitly changes both magnitude and direction in a coupled way. DoRA decouples these: the direction W/||W|| receives the LoRA update, and a separate trainable magnitude vector m scales each row or column independently.

This decomposition requires only d additional parameters per weight matrix (the magnitude vector) beyond standard LoRA, yet consistently improves performance across commonsense reasoning, visual instruction tuning, and image generation tasks.

## Key Concepts

- **Magnitude component** - trainable vector m scaling each row/column of weight matrix
- **Direction component** - unit-norm W/||W|| receives low-rank LoRA update
- **Decoupled learning** - direction and magnitude updated independently during training
- **Gradient analysis** - full FT gradient patterns differ for magnitude vs direction
- **LoRA limitation** - coupled BA update cannot independently control magnitude/direction
- **Minimal overhead** - d extra params per layer (magnitude vector length = output dim)
- **Forward pass** - h = m ⊙ normalize(W + BA) · x (simplified; see paper for exact form)
- **Empirical gains** - consistent improvements over LoRA on Llama, ViT, and Stable Diffusion

