---
title: Merging LoRA adapters before serving
layout: default
---

# Merging LoRA adapters before serving

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **Merging LoRA adapters before serving**

---

## Overview

Merging LoRA adapters into base model weights produces a standalone model without adapter overhead at inference time. The merge operation computes W' = W + (α/r)BA for each targeted layer, baking the fine-tuned adaptation into the base weights.

Merged models can then be quantized (GPTQ/AWQ), exported to GGUF, or served without PEFT library dependencies. This simplifies deployment pipelines and eliminates per-request adapter loading latency.

Merge before quantizing for best results: quantizing the merged full-precision model preserves adapter contributions better than quantizing the base and keeping adapters separate.

## Key Concepts

- **Merge formula** - W' = W + (α/r)·BA for each LoRA-targeted layer
- **PEFT merge_and_unload()** - Hugging Face API for one-step merge and cleanup
- **Zero inference overhead** - merged model runs at same speed as base model
- **Quantize after merge** - GPTQ/AWQ on merged model for best quality
- **Multiple adapters** - can merge sequentially; order may affect result
- **SVD merge** - alternative method for combining multiple LoRA adapters
- **Export formats** - merged model exportable to GGUF, ONNX, TensorRT
- **Reversibility** - merge is destructive; keep adapter checkpoint for re-merging

