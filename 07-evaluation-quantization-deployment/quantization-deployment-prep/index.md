---
title: Quantization & Deployment Prep
layout: default
---

# Quantization & Deployment Prep

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/)

---

## Overview

Quantization reduces model precision to shrink memory footprint and accelerate inference-with minimal quality loss when applied correctly. This section covers post-training quantization methods and the deployment prep steps that follow fine-tuning.

Quantization is often the difference between a model that fits on one GPU and one that requires a cluster.

## Key Concepts

- Apply GPTQ for post-training weight quantization with calibration data
- Use AWQ to protect salient weights during activation-aware quantization
- Configure BNB NF4 quantization for QLoRA fine-tuning and inference
- Evaluate FP8 quantization for H100-class hardware acceleration
- Merge LoRA adapter weights into base model before serving
- Serve multiple LoRA adapters from a single base model checkpoint
- Select inference frameworks based on latency, throughput, and hardware targets

## Topics

- [GPTQ](./gptq/)
- [AWQ](./awq/)
- [BNB NF4](./bnb-nf4/)
- [FP8](./fp8/)
- [Merging LoRA adapters before serving](./merging-lora-adapters/)
- [Inference frameworks](./inference-frameworks/)
- [Serving multiple LoRA adapters from one base model](./serving-multiple-lora/)
- [GGUF format](./gguf-format/)
- [llama.cpp](./llama-cpp/)
- [Speculative Decoding & Inference](./speculative-decoding/)
