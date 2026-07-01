---
title: vLLM
layout: default
---

# vLLM

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Attention Mechanism Variants](/03-inference-optimization-scaling-laws/attention-mechanism-variants/) · **vLLM**

---

## Overview

**vLLM** is a high-throughput LLM inference and serving engine built around PagedAttention, continuous batching, and optimized CUDA kernels. It provides an OpenAI-compatible API server and a Python library for programmatic inference, supporting most popular open-weight models (LLaMA, Mistral, Qwen, etc.).

vLLM achieves 2–4× higher throughput than naive HuggingFace Transformers serving by efficiently managing GPU memory and batching requests dynamically. Its `LLM` class provides a simple interface for offline batch inference, while `vllm serve` launches a production-ready API server with streaming, batching, and multi-GPU tensor parallelism.

Key features include automatic prefix caching, speculative decoding support, quantization (AWQ, GPTQ, FP8), and integration with popular serving frameworks. vLLM has become the de facto standard for self-hosted LLM deployment in production environments.

## Key Concepts

- **PagedAttention engine** - Core memory management enabling efficient multi-request serving
- **Continuous batching** - Requests enter and leave the batch dynamically without waiting for full completion
- **OpenAI-compatible API** - Drop-in replacement for OpenAI API with `/v1/completions` and `/v1/chat/completions`
- **`LLM` Python class** - Simple API: `LLM(model="meta-llama/Llama-2-7b")` then `llm.generate(prompts)`
- **Tensor parallelism** - Multi-GPU model sharding for models too large for a single GPU
- **Prefix caching** - Automatically caches KV blocks for shared prompt prefixes across requests
- **Quantization support** - AWQ, GPTQ, FP8, and SqueezeLLM for reduced memory and faster inference
- **Production deployment** - Used by companies for self-hosted LLM serving at scale with minimal engineering overhead

