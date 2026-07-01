---
title: AWQ
layout: default
---

# AWQ

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **AWQ**

---

## Overview

AWQ (Activation-aware Weight Quantization) identifies salient weights by analyzing activation distributions rather than weight magnitudes alone. Weights corresponding to channels with larger activation magnitudes are quantized with higher precision or protected from quantization.

AWQ achieves better accuracy than GPTQ at 4-bit on many models because it considers how weights are actually used during inference, not just their static values. The method requires a small calibration dataset (128 samples) to collect activation statistics.

AWQ is supported by vLLM, SGLang, and llama.cpp, and is increasingly preferred over GPTQ for new deployments due to better accuracy-per-bit efficiency.

## Key Concepts

- **Activation-aware** - saliency determined by activation magnitudes, not weight values
- **Calibration dataset** - ~128 samples needed to collect activation statistics
- **Salient weight protection** - important channels quantized with higher precision
- **4-bit default** - standard AWQ uses 4-bit with group size 128
- **vs GPTQ** - typically better accuracy at same bit width on Llama and Mistral
- **AutoAWQ library** - standard implementation; integrates with Hugging Face
- **Zero-point quantization** - asymmetric quantization for better dynamic range
- **Inference kernels** - optimized CUDA kernels in vLLM and SGLang for AWQ models

