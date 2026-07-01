---
title: llama.cpp
layout: default
---

# llama.cpp

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **llama.cpp**

---

## Overview

llama.cpp is a C/C++ inference engine for running LLMs locally on CPU, GPU, and Apple Silicon with minimal dependencies. It pioneered efficient quantized inference and the GGUF format, enabling consumer hardware to run large models.

llama.cpp supports CUDA, Metal (Apple), Vulkan, and SYCL backends for GPU acceleration, with CPU fallback for environments without GPU. It provides both a CLI tool and an OpenAI-compatible HTTP server for integration.

While vLLM and SGLang dominate datacenter serving, llama.cpp remains the standard for edge deployment, local development, and resource-constrained environments.

## Key Concepts

- **C/C++ implementation** - minimal dependencies; runs on virtually any hardware
- **GGUF format** - native support for all GGUF quantization levels
- **Multi-backend** - CUDA, Metal, Vulkan, SYCL, and pure CPU execution
- **OpenAI-compatible server** - `./server -m model.gguf` exposes /v1/chat/completions
- **Apple Silicon** - Metal backend provides excellent performance on M-series Macs
- **Context management** - efficient KV cache with flash attention support
- **Embedding mode** - can extract embeddings for RAG applications
- **Use cases** - local dev, edge deployment, privacy-sensitive applications

