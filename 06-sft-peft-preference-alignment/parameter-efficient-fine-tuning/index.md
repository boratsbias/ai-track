---
title: Parameter-Efficient Fine-Tuning (PEFT)
layout: default
---

# Parameter-Efficient Fine-Tuning (PEFT)

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/)

---

## Overview

Full fine-tuning updates every parameter-prohibitively expensive for 70B+ models. PEFT methods like LoRA exploit the insight that fine-tuning operates in a low intrinsic dimension, enabling adaptation with a tiny fraction of trainable parameters.

This section covers LoRA, QLoRA, DoRA, AdaLoRA, and LoRA+ with practical guidance on rank selection and quantization.

## Key Concepts

- Explain the intrinsic dimensionality hypothesis for low-rank adaptation
- Implement LoRA by injecting trainable rank-decomposition matrices into attention layers
- Apply QLoRA to fine-tune quantized models on consumer GPUs
- Compare DoRA's magnitude-direction decomposition against standard LoRA
- Use AdaLoRA for adaptive rank allocation across layers
- Apply LoRA+ learning rate asymmetry for improved convergence
- Select LoRA rank, target modules, and alpha scaling for task requirements

## Topics

- [The intrinsic dimensionality insight](./intrinsic-dimensionality-insight/)
- [LoRA](./lora/)
- [QLoRA](./qlora/)
- [DoRA](./dora/)
- [AdaLoRA](./adalora/)
- [LoRA+](./lora-plus/)
