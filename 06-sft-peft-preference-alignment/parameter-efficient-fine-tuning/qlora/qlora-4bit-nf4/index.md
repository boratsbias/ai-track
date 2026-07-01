---
title: QLoRA 4-bit NF4
layout: default
---

# QLoRA 4-bit NF4

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **QLoRA 4-bit NF4**

---

## Overview

NF4 (NormalFloat 4-bit) is a quantization data type designed specifically for neural network weights that follow a zero-centered normal distribution. Unlike uniform quantization, NF4 allocates more quantization levels near zero where most weight values concentrate.

NF4 uses a fixed set of 16 values (4-bit) derived from the standard normal distribution, ensuring optimal representation of typical weight magnitudes. Combined with block-wise quantization (e.g., 64-element blocks each with its own scale factor), NF4 achieves better accuracy than naive 4-bit rounding.

In QLoRA, NF4 is applied to frozen base model weights while LoRA adapters remain in bfloat16/float16. The dequantization happens on-the-fly during the forward pass.

## Key Concepts

- **NormalFloat** - 4-bit type optimized for normally-distributed weight values
- **16 quantization levels** - fixed values derived from N(0,1) distribution
- **Block-wise quantization** - independent scale per block (typically 64 elements)
- **Information-theoretically optimal** - for normally distributed data at 4 bits
- **Dequantization** - weights dequantized to fp16/bf16 during forward pass
- **bitsandbytes NF4** - `load_in_4bit=True, bnb_4bit_quant_type='nf4'`
- **vs FP4** - NF4 outperforms standard FP4 for neural network weight distributions
- **Storage** - 4 bits per weight + block scale factors; ~4× memory reduction

