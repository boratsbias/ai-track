---
title: LoRA+
layout: default
---

# LoRA+

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **LoRA+**

---

## Overview

LoRA+ is an optimization of standard LoRA that uses different learning rates for the A and B matrices. The key finding is that B should use a higher learning rate than A (typically η_B = λ·η_A with λ=16–32) to improve convergence speed and final model quality.

In standard LoRA, A and B share the same learning rate, but their roles are asymmetric: A projects input to rank space, B projects back to output space. LoRA+ exploits this asymmetry with a simple hyperparameter change and no architectural modification.

LoRA+ achieves up to 2× faster convergence and better final performance on GLUE and other benchmarks, making it a recommended default over standard LoRA when the training framework supports separate learning rates.

## Key Concepts

- **Asymmetric learning rates** - different η for matrix A vs matrix B
- **Lambda ratio** - η_B = λ × η_A; typical λ = 16 to 32
- **No architecture change** - same LoRA structure, only optimizer config differs
- **Faster convergence** - reaches target performance in fewer training steps
- **Quality improvement** - better final metrics vs same-rank standard LoRA
- **Implementation** - parameter groups in optimizer with separate lr for A and B
- **Embedding layers** - optionally apply higher lr to embedding LoRA if used
- **Recommended default** - use LoRA+ learning rate ratio when framework supports it

## Subtopics

- [LoRA+ Learning Rates](./lora-plus-learning-rates/)

