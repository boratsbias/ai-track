---
title: QLoRA Paged Optimizers
layout: default
---

# QLoRA Paged Optimizers

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **QLoRA Paged Optimizers**

---

## Overview

Paged optimizers in QLoRA use NVIDIA unified memory to handle GPU memory spikes during training. When a batch causes temporary VRAM overflow-common with long sequences or large batch sizes-the optimizer automatically pages memory to CPU RAM rather than crashing with OOM errors.

This is analogous to virtual memory in operating systems: the training process sees a contiguous memory space while the runtime moves pages between GPU and CPU as needed. The tradeoff is slower training during paging events, but it enables fine-tuning configurations that would otherwise be impossible on available hardware.

PagedAdamW and PagedAdamW32bit are the standard optimizer choices in QLoRA training scripts. Enable paging when pushing VRAM limits with large models or long context lengths.

## Key Concepts

- **Unified memory** - GPU and CPU memory managed as single addressable space
- **OOM prevention** - automatic paging to CPU RAM during memory spikes
- **PagedAdamW** - 8-bit paged AdamW optimizer for QLoRA training
- **Performance tradeoff** - paging events slow training but prevent crashes
- **When to enable** - training near VRAM limit with long sequences or large batches
- **bitsandbytes integration** - `optim='paged_adamw_32bit'` in training config
- **Alternative** - gradient checkpointing reduces memory without paging overhead
- **Combined strategy** - use paging + gradient checkpointing + small batch for max model size

