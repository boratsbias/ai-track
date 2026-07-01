---
title: "Module 07: Evaluation, Quantization, Deployment & Fine-Tuning Tooling"
layout: default
---

# Module 07: Evaluation, Quantization, Deployment & Fine-Tuning Tooling

[Home](/) · **Module 07**

---

## Overview

Fine-tuning without evaluation is guesswork; deployment without quantization is cost-prohibitive. This module covers the full path from benchmarking fine-tuned models, through quantization for efficient inference, to production tooling and serving frameworks.

These skills bridge the gap between a training checkpoint and a model serving real users at acceptable cost.

## Key Concepts

- Integrate evaluation into every fine-tuning workflow iteration
- Design domain-specific benchmarks beyond generic leaderboard metrics
- Apply GPTQ, AWQ, BNB NF4, and FP8 quantization for inference efficiency
- Merge LoRA adapters and serve multiple adapters from one base model
- Select inference frameworks (vLLM, TGI, llama.cpp) for deployment constraints
- Compare fine-tuning tooling: TRL, Unsloth, Axolotl, LLaMA-Factory
- Plan the full fine-tune → evaluate → quantize → deploy pipeline

## Sections

- [Evaluation](./evaluation/)
- [Quantization & Deployment Prep](./quantization-deployment-prep/)
- [Tooling & Frameworks](./tooling-frameworks/)
