---
title: Inference frameworks
layout: default
---

# Inference frameworks

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **Inference frameworks**

---

## Overview

Production LLM inference requires specialized serving frameworks that optimize throughput, latency, and memory through techniques like continuous batching, PagedAttention, tensor parallelism, and quantization kernel fusion.

vLLM and SGLang are the leading open-source datacenter inference frameworks, both supporting continuous batching, multi-LoRA, speculative decoding, and multiple quantization formats. TGI (Text Generation Inference) from Hugging Face is another production option with strong enterprise support.

Framework choice depends on deployment constraints: vLLM for maximum throughput, SGLang for complex workflows (agents, structured output), llama.cpp for edge/local.

## Key Concepts

- **Continuous batching** - dynamically batch requests at token level for GPU utilization
- **PagedAttention** - efficient KV cache memory management (vLLM innovation)
- **Tensor parallelism** - split model across multiple GPUs for large models
- **OpenAI-compatible API** - standard /v1/chat/completions endpoint for integration
- **Quantization support** - AWQ, GPTQ, FP8, BnB natively in serving runtimes
- **Multi-LoRA** - serve many fine-tuned variants from shared base model
- **Framework comparison** - vLLM (throughput), SGLang (flexibility), TGI (enterprise)
- **Monitoring** - Prometheus metrics for latency, throughput, and queue depth

## Subtopics

- [vLLM](./vllm-inference/)
- [SGLang](./sglang/)

