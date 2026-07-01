---
title: Inference with MoE
layout: default
---

# Inference with MoE

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **Inference with MoE**

---

## Overview

MoE inference activates only k of N experts per token, reducing compute compared to a dense model with equivalent total parameters. However, all expert weights must remain in memory (or be quickly accessible), so memory requirements scale with total parameters, not active parameters.

Inference frameworks like vLLM and SGLang support MoE models with expert parallelism across GPUs. Mixtral 8x7B (47B total, 13B active) runs on a single A100 80GB; Mixtral 8x22B requires multi-GPU setup.

The key inference metric is active parameters (k experts × expert size), not total parameters. This determines latency and throughput, while total parameters determine memory requirements.

## Key Concepts

- **Active vs total params** - latency determined by active; memory by total parameters
- **Expert loading** - all experts in GPU memory; only k computed per token
- **Mixtral 8x7B** - 47B total, 13B active; runs on single A100 80GB
- **Expert parallelism** - distribute experts across GPUs for large MoE models
- **Batch efficiency** - larger batches improve GPU utilization for MoE routing
- **vLLM MoE support** - optimized kernels for Mixtral and other MoE architectures
- **Quantization** - AWQ/GPTQ MoE models reduce memory for all expert weights
- **Latency profile** - similar to dense model with active parameter count

