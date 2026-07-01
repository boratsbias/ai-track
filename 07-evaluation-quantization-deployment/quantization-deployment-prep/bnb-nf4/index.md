---
title: BNB NF4
layout: default
---

# BNB NF4

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **BNB NF4**

---

## Overview

BitsAndBytes NF4 quantization provides runtime 4-bit weight storage with on-the-fly dequantization during inference. Unlike GPTQ/AWQ which produce static quantized checkpoints, BnB quantization happens at model load time and supports QLoRA training workflows.

NF4 (NormalFloat 4-bit) is optimized for normally-distributed neural network weights. Combined with double quantization of scale factors, BnB achieves ~4× memory reduction with minimal quality loss. It is the standard for QLoRA fine-tuning and interactive inference on limited GPU memory.

BnB 4-bit is ideal when you need to load a large model for fine-tuning or inference without pre-quantizing, accepting slightly higher latency than dedicated GPTQ/AWQ inference kernels.

## Key Concepts

- **Runtime quantization** - applied at model load, not pre-computed offline
- **NF4 data type** - 4-bit NormalFloat optimized for weight distributions
- **Double quantization** - compresses block scale factors for additional savings
- **QLoRA training** - standard base model quantization for LoRA fine-tuning
- **bitsandbytes library** - `load_in_4bit=True` in Hugging Face transformers
- **Memory reduction** - ~4× vs fp16; enables 70B inference on single 48GB GPU
- **Latency tradeoff** - on-the-fly dequantization slower than static GPTQ/AWQ kernels
- **Use case** - fine-tuning workflows and prototyping; use AWQ/GPTQ for production serving

