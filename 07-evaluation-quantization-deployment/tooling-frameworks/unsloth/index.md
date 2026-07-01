---
title: Unsloth
layout: default
---

# Unsloth

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **Unsloth**

---

## Overview

Unsloth is an optimization library that accelerates LLM fine-tuning by 2–5× through custom Triton kernels for LoRA, QLoRA, and full fine-tuning. It reduces VRAM usage by 50–80% compared to standard Hugging Face training, enabling larger models and batch sizes on consumer GPUs.

Unsloth supports Llama, Mistral, Gemma, Qwen, and Phi architectures with optimized kernels for attention, LoRA layers, and gradient checkpointing. It integrates with TRL for SFT and DPO training with minimal code changes.

Unsloth is ideal for rapid experimentation and fine-tuning on limited hardware, with free tier for personal use and commercial licensing for production.

## Key Concepts

- **2–5× training speedup** - custom Triton kernels for attention and LoRA operations
- **50–80% VRAM reduction** - optimized memory management vs standard HF training
- **Model support** - Llama 3, Mistral, Gemma, Qwen, Phi architectures
- **QLoRA optimized** - fast 4-bit fine-tuning with bitsandbytes integration
- **TRL integration** - SFTTrainer and DPOTrainer with Unsloth optimizations
- **Free tier** - free for personal/research; commercial license for production
- **Notebooks** - Google Colab notebooks for common fine-tuning workflows
- **Export** - merge and export to GGUF for llama.cpp deployment

