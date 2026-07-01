---
title: Quantization
layout: default
---

# Quantization

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Small Language Models](/10-small-language-models-distillation/small-language-models/) · **Quantization**

---

## Overview

Quantization reduces the numerical precision of model weights and activations-typically from 32-bit or 16-bit floating point to 8-bit integers or 4-bit formats-shrinking memory footprint and accelerating inference on supported hardware. For SLMs, quantization is often the final deployment step that makes a model runnable on mobile NPUs or CPU-only environments.

Post-training quantization (PTQ) converts a trained model without retraining-fast but may degrade quality, especially at 4-bit. Quantization-aware training (QAT) simulates low-precision arithmetic during fine-tuning, recovering accuracy at the cost of additional training. GPTQ, AWQ, and similar methods optimize per-layer quantization scales to minimize error.

The tradeoff curve is steep below 4-bit: INT8 usually preserves quality well; INT4 is standard for edge LLM deployment; sub-4-bit remains experimental for general language tasks. Activation quantization adds further savings but complicates implementation.

Quantization interacts with other techniques: a distilled 1B model at 4-bit may fit where an 8-bit 3B model cannot-effectively changing the viable scale choice for a given hardware budget.

## Key Concepts

- **Weight quantization**: Lower bit-width storage for model parameters (FP16 → INT8 → INT4).
- **Activation quantization**: Compress intermediate tensors during inference for additional speedup.
- **PTQ vs QAT**: Post-training conversion is fast; quantization-aware training preserves accuracy better.
- **GPTQ/AWQ**: Data-driven methods finding optimal per-channel quantization scales.
- **Memory savings**: 4-bit weights use roughly 4× less memory than 16-bit at same parameter count.
- **Hardware support**: Speed gains require kernels on target device (CUDA, CoreML, NNAPI, etc.).
- **Accuracy degradation**: Aggressive quantization hurts reasoning and rare-token generation more.
- **Mixed precision**: Sensitive layers stay at higher precision while others quantize aggressively.

