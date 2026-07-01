---
title: The Dense Model Scaling Problem
layout: default
---

# The Dense Model Scaling Problem

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **The Dense Model Scaling Problem**

---

## Overview

Scaling dense transformer models faces fundamental compute and memory barriers. Doubling model parameters roughly doubles FLOPs per token during both training and inference, making larger dense models exponentially more expensive to train and serve.

GPT-3 (175B) demonstrated that scale improves capability but required thousands of GPUs for training and specialized infrastructure for inference. The dense scaling path hits practical limits: memory bandwidth, training stability, and inference latency all degrade as models grow.

Mixture of Experts (MoE) was proposed to decouple total model capacity from per-token compute, enabling models with trillions of parameters that activate only a fraction per token.

## Key Concepts

- **Quadratic cost** - dense model FLOPs scale linearly with parameter count per token
- **Memory wall** - GPU memory limits maximum model size for inference
- **Training cost** - GPT-3 training estimated at $4–12M; larger models prohibitively expensive
- **Inference latency** - larger dense models have higher per-token latency
- **Diminishing returns** - capability gains per parameter decrease at extreme scales
- **Bandwidth bottleneck** - memory bandwidth, not compute, limits inference throughput
- **MoE motivation** - increase total parameters without proportional compute increase
- **Sparse activation** - MoE activates only k of N experts per token

