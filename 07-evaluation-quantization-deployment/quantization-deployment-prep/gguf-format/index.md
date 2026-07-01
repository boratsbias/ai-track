---
title: GGUF format
layout: default
---

# GGUF format

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **GGUF format**

---

## Overview

GGUF (GPT-Generated Unified Format) is a binary file format designed for efficient local LLM inference with llama.cpp. It stores model weights, tokenizer vocabulary, and metadata in a single file with support for multiple quantization levels (Q4_K_M, Q5_K_S, Q8_0, etc.).

GGUF replaced the earlier GGML format and supports memory-mapped loading, enabling models larger than available RAM to run via disk paging. Quantization is applied during conversion, producing files from ~3GB (7B Q4) to ~40GB (70B Q8).

GGUF is the standard format for local inference tools: Ollama, LM Studio, llama.cpp CLI, and KoboldCpp all consume GGUF models.

## Key Concepts

- **Single file** - weights, tokenizer, and metadata in one binary file
- **Quantization levels** - Q2_K through Q8_0; Q4_K_M popular balance of size/quality
- **Memory mapping** - mmap enables running models larger than physical RAM
- **llama.cpp native** - format designed specifically for llama.cpp inference engine
- **Conversion tools** - convert_hf_to_gguf.py converts Hugging Face models to GGUF
- **K-quants** - Q4_K_M, Q5_K_M use mixed precision for better accuracy per bit
- **Metadata** - stores architecture, context length, chat template in file header
- **Ecosystem** - Ollama, LM Studio, GPT4All, KoboldCpp all use GGUF

