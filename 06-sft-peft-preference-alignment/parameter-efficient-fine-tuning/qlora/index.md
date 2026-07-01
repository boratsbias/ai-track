---
title: QLoRA
layout: default
---

# QLoRA

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **QLoRA**

---

## Overview

QLoRA (Quantized LoRA) enables fine-tuning large LLMs on consumer GPUs by quantizing the frozen base model to 4-bit NormalFloat (NF4) while training LoRA adapters in 16-bit precision. This reduces base model memory by ~4× without significant quality loss.

QLoRA introduced three key innovations: 4-bit NF4 quantization optimized for normally-distributed weights, double quantization to compress quantization constants, and paged optimizers to handle memory spikes during training.

With QLoRA, fine-tuning a 65B model requires ~48GB VRAM instead of ~780GB for full 16-bit fine-tuning, democratizing large model adaptation.

## Code Example

```python
from transformers import BitsAndBytesConfig
from peft import LoraConfig, get_peft_model

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.bfloat16,
)
model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3-8B", quantization_config=bnb_config)
model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, target_modules="all-linear"))
```

## Key Concepts

- **4-bit NF4** - NormalFloat quantization for normally-distributed weight values
- **Double quantization** - quantize the quantization constants for additional savings
- **Paged optimizers** - offload optimizer states to CPU RAM during memory spikes
- **LoRA on top** - train 16-bit adapters while base weights stay in 4-bit
- **bitsandbytes** - library providing 4-bit/8-bit quantization kernels
- **Memory math** - 65B model ~48GB VRAM with QLoRA vs ~780GB full fine-tune
- **Quality parity** - matches 16-bit LoRA on most benchmarks when configured correctly
- **Inference note** - merge adapters then re-quantize for deployment, or serve with BnB

## Interview Questions

**Q: What is QLoRA and what problem does it solve?**
A: QLoRA quantizes the frozen base model to 4-bit NormalFloat while training LoRA adapters in 16-bit precision. This reduces base model memory by ~4×, enabling fine-tuning a 65B model on ~48GB VRAM instead of ~780GB for full 16-bit fine-tuning. It democratizes large model adaptation on consumer and single-GPU setups.

**Q: What are the three key innovations in QLoRA?**
A: First, 4-bit NF4 quantization optimized for normally-distributed weights—better than uniform int4 for neural network weight distributions. Second, double quantization that compresses the quantization constants themselves for additional savings. Third, paged optimizers that offload optimizer states to CPU RAM during memory spikes, preventing OOM during training.

**Q: How does QLoRA compare to regular LoRA in terms of quality?**
A: When configured correctly, QLoRA matches 16-bit LoRA on most benchmarks—the 4-bit base weights don't degrade adapter training quality because adapters are trained in fp16/bf16 and the base weights are frozen. The main risk is numerical issues if NF4 or double quant settings are wrong, but standard configs work well in practice.

**Q: When would you use QLoRA vs LoRA vs full fine-tuning?**
A: QLoRA when GPU memory is the bottleneck—you want to fine-tune 70B on a single A100. Regular LoRA when you have enough memory to load the base model in fp16/bf16 and want faster training without dequantization overhead. Full fine-tuning when you need maximum performance and have the compute budget. QLoRA is the go-to for open-source fine-tuning on limited hardware.

## Subtopics

- [QLoRA 4-bit NF4](./qlora-4bit-nf4/)
- [QLoRA Double Quantization](./qlora-double-quantization/)
- [QLoRA Paged Optimizers](./qlora-paged-optimizers/)

