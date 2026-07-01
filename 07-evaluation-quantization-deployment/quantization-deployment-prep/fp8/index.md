---
title: FP8
layout: default
---

# FP8

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **FP8**

---

## Overview

FP8 (8-bit floating point) quantization uses the E4M3 and E5M2 formats standardized in NVIDIA Hopper (H100) and Ada architectures. FP8 provides 2× memory reduction vs FP16 with hardware-accelerated matrix operations on supported GPUs.

FP8 training and inference are natively supported on H100 via Transformer Engine and in frameworks like vLLM and SGLang. FP8 generally preserves accuracy better than 4-bit methods because the dynamic range and precision of 8-bit float exceeds 4-bit integer quantization.

FP8 is becoming the production standard for datacenter LLM inference on Hopper GPUs, offering the best accuracy-latency-memory tradeoff when hardware supports it.

## Key Concepts

- **E4M3 format** - 4 exponent + 3 mantissa bits; used for weights and activations
- **E5M2 format** - 5 exponent + 2 mantissa bits; used for gradients in training
- **Hopper native** - H100 Tensor Cores accelerate FP8 matrix multiplication
- **Transformer Engine** - NVIDIA library for FP8 training and inference
- **2× memory savings** - vs FP16/BF16 with better accuracy than 4-bit methods
- **vLLM FP8** - `--quantization fp8` for FP8 KV cache and weight quantization
- **Calibration** - per-tensor or per-block scaling factors for dynamic range
- **When to use** - production inference on H100/H200; not available on consumer GPUs

