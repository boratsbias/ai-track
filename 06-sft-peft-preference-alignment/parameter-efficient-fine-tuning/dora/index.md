---
title: DoRA
layout: default
---

# DoRA

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **DoRA**

---

## Overview

DoRA (Weight-Decomposed Low-Rank Adaptation) decomposes pre-trained weights into magnitude and direction components, applying LoRA only to the directional component while learning a separate magnitude vector. This closer mimics the learning pattern of full fine-tuning.

Research shows full fine-tuning primarily updates weight direction while magnitude changes are secondary. Standard LoRA conflates both, which may explain its slight quality gap vs full fine-tuning on some tasks. DoRA closes this gap with minimal additional parameters (one magnitude vector per weight matrix).

DoRA is available in the PEFT library and can be used as a drop-in replacement for LoRA with comparable memory requirements and training time.

## Key Concepts

- **Weight decomposition** - W = m · (W/||W||); magnitude m and unit direction W/||W||
- **Directional LoRA** - low-rank update applied to direction component only
- **Magnitude vector** - trainable per-row or per-column magnitude scaling
- **Full FT mimicry** - better matches full fine-tuning learning dynamics
- **Quality improvement** - closes LoRA vs full FT gap on several benchmarks
- **Parameter overhead** - one additional vector per targeted weight matrix
- **PEFT support** - `PeftType.LORA` with `use_dora=True` in PEFT config
- **Inference merge** - can merge DoRA updates into base weights like standard LoRA

## Subtopics

- [DoRA Magnitude + Direction](./dora-magnitude-direction/)

