---
title: QLoRA Double Quantization
layout: default
---

# QLoRA Double Quantization

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **QLoRA Double Quantization**

---

## Overview

Double quantization applies a second round of quantization to the block-level scale factors themselves. In standard block-wise 4-bit quantization, each block stores a 32-bit scale factor-across billions of parameters, these constants add significant memory overhead.

QLoRA quantizes these scale factors to 8-bit using a single global scale, reducing the memory footprint of quantization metadata by an additional ~0.37 bits per parameter. This small optimization matters at 65B+ scale.

Double quantization is enabled by default in QLoRA configurations and has negligible impact on model quality while providing meaningful memory savings.

## Key Concepts

- **First quantization** - weight values to 4-bit NF4 with per-block fp32 scales
- **Second quantization** - block scale factors compressed to 8-bit with global scale
- **Memory savings** - ~0.37 bits/param additional reduction in quantization overhead
- **Default enabled** - `bnb_4bit_use_double_quant=True` in standard QLoRA configs
- **Quality impact** - negligible degradation; scales are less sensitive to precision loss
- **Cumulative effect** - combined with NF4, enables 65B fine-tuning on single GPU
- **Implementation** - handled automatically by bitsandbytes library
- **When it matters** - most impactful at 30B+ parameter scales

