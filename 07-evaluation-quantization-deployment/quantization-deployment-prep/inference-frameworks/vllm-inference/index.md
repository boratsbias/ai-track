---
title: vLLM
layout: default
---

# vLLM

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **vLLM**

---

## Overview

vLLM is the most widely deployed open-source LLM inference engine, built around PagedAttention for efficient KV cache management and continuous batching for high throughput. It supports all major model architectures and quantization formats.

vLLM achieves 2–4× higher throughput than naive Hugging Face generate() through continuous batching: new requests join ongoing batches without waiting for current batches to complete. PagedAttention eliminates KV cache memory fragmentation.

Production features include tensor parallelism, pipeline parallelism, multi-LoRA serving, speculative decoding, and an OpenAI-compatible API server.

## Key Concepts

- **PagedAttention** - virtual memory-inspired KV cache; eliminates fragmentation
- **Continuous batching** - requests join/leave batches at each decoding step
- **OpenAI API server** - `vllm serve model_name` exposes standard endpoints
- **Tensor parallelism** - `--tensor-parallel-size N` for multi-GPU inference
- **Quantization** - AWQ, GPTQ, FP8, SqueezeLLM natively supported
- **Multi-LoRA** - `--enable-lora` for serving multiple adapters
- **Speculative decoding** - `--speculative-model` for draft-based acceleration
- **Production adoption** - used by Together AI, Replicate, and many enterprises

