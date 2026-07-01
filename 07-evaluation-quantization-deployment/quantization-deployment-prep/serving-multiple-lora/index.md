---
title: Serving multiple LoRA adapters from one base model
layout: default
---

# Serving multiple LoRA adapters from one base model

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **Serving multiple LoRA adapters from one base model**

---

## Overview

Multi-LoRA serving loads one base model and dynamically applies different LoRA adapters per request, enabling a single GPU to serve many fine-tuned variants without storing full model copies. This is essential for multi-tenant platforms and A/B testing workflows.

vLLM and SGLang support multi-LoRA serving with adapter hot-swapping: adapters are loaded into GPU memory on demand and applied during the forward pass. Memory overhead per adapter is small (rank × dimensions) compared to full models.

Design considerations include adapter cache size, loading latency for cold adapters, and ensuring base model compatibility across all adapters in the pool.

## Key Concepts

- **Shared base model** - one copy of base weights serves all adapter variants
- **Per-request adapter** - API specifies adapter ID; server applies at inference
- **vLLM multi-LoRA** - `--enable-lora` with `--lora-modules` for adapter registry
- **SGLang support** - native multi-LoRA with efficient adapter switching
- **Memory efficiency** - adapter weights ~10–100MB vs full model ~10–100GB
- **Cold start latency** - first request with unseen adapter incurs load time
- **Adapter cache** - keep frequently used adapters in GPU memory
- **Compatibility** - all adapters must target same base model architecture and version

