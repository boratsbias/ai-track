---
title: The compute budget problem (links back to Scaling Laws)
layout: default
---

# The compute budget problem (links back to Scaling Laws)

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Pre-Training Deep Dive](/04-llm-lifecycle-pretraining/pre-training-deep-dive/) · **The compute budget problem (links back to Scaling Laws)**

---

## Overview

The **compute budget problem** in LLM development is deciding how to allocate limited GPU resources across model size, training data, and training duration. Given a fixed budget (e.g., 1000 GPU-hours), should you train a larger model on less data, a smaller model on more data, or invest in post-training instead of pre-training?

Chinchilla scaling laws provide the theoretical answer: for compute-optimal pre-training, model parameters and training tokens should scale equally. But in practice, teams face additional constraints-inference cost favors smaller models, data availability limits corpus size, and time-to-market pressures favor skipping CPT in favor of direct SFT on existing base models.

The compute budget problem also applies to adaptation: given 100 GPU-hours, is it better to spend them on CPT (domain knowledge) or SFT (task-specific behavior)? The answer depends on whether the bottleneck is knowledge (CPT) or behavior (SFT).

## Key Concepts

- **Fixed compute constraint** - Total FLOPs or GPU-hours available; must allocate across size, data, and phases
- **Chinchilla guidance** - ~20 tokens per parameter for compute-optimal pre-training
- **Inference cost tradeoff** - Larger models cost more to serve; smaller well-trained models may be more economical
- **Data availability ceiling** - Domain-specific CPT limited by how much quality text you can source
- **Phase allocation** - Split budget between pre-training, CPT, SFT, and RLHF based on bottlenecks
- **FLOPs estimation** - Training cost ≈ `6 × N × D` FLOPs; use to compare training configurations
- **Time-to-market** - Starting from an existing base model vs pre-training from scratch saves months of compute
- **ROI analysis** - Measure downstream task improvement per GPU-hour for CPT vs SFT vs RLHF

