---
title: Training Compute-Optimal Large Language Models
layout: default
---

# Training Compute-Optimal Large Language Models

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Scaling Laws for LLMs](/03-inference-optimization-scaling-laws/scaling-laws-for-llms/) · **Training Compute-Optimal Large Language Models**

---

## Overview

Given a fixed compute budget, there is an **optimal allocation** between model size and training data that minimizes loss. Training a model too large for its data leaves compute wasted on undertrained parameters; training too small a model on too much data hits diminishing returns. Kaplan et al. (2020) found that optimal model size scales as `N ∝ C^0.73` and optimal training tokens as `D ∝ C^0.27`.

This means that as compute increases 10×, the optimal model should grow ~5× in parameters while training data grows ~2×. The implication challenged the prevailing "train bigger models on fixed data" approach (GPT-3: 175B params, 300B tokens) and motivated the Chinchilla findings.

Understanding compute-optimal training is essential for anyone building or fine-tuning LLMs. It determines whether your compute is better spent on a larger model with less data, or a smaller model trained longer on more data.

## Key Concepts

- **Compute-optimal frontier** - The Pareto-optimal tradeoff curve between model size and training tokens for fixed compute
- **Kaplan optimal exponents** - `N_opt ∝ C^0.73`, `D_opt ∝ C^0.27` from original OpenAI scaling laws
- **Undertraining** - Model too large for its data; parameters not fully utilized; wasteful at inference too
- **Overtraining (data)** - Model too small for available data; hits capacity ceiling before compute is exhausted
- **FLOPs estimation** - Training compute ≈ `6 × N × D` FLOPs for standard transformer training
- **Inference cost coupling** - Larger models cost more at inference; compute-optimal sizing affects serving economics
- **Budget planning** - Given C FLOPs, compute N_opt and D_opt before starting training
- **Empirical validation** - Scaling law predictions tested across orders of magnitude in model size and compute

