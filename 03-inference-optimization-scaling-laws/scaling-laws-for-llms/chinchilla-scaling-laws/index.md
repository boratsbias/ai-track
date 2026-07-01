---
title: Chinchilla Scaling Laws
layout: default
---

# Chinchilla Scaling Laws

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Scaling Laws for LLMs](/03-inference-optimization-scaling-laws/scaling-laws-for-llms/) · **Chinchilla Scaling Laws**

---

## Overview

The **Chinchilla scaling laws** (Hoffmann et al., 2022) revised Kaplan's recommendations by showing that LLMs should be trained on **~20 tokens per parameter** for compute-optimal performance-far more data than previously used. Chinchilla (70B params, 1.4T tokens) outperformed Gopher (280B params, 300B tokens) using the same training compute, demonstrating that most existing LLMs were significantly **undertrained**.

Chinchilla's key finding: for a given compute budget, model size and training tokens should scale **equally** (`N_opt ∝ C^0.5`, `D_opt ∝ C^0.5`), not with the 0.73/0.27 split Kaplan proposed. This means a 10× compute increase should grow both model size and data by ~3.2× each.

These revised laws directly influenced subsequent model development: LLaMA (7B trained on 1T tokens), LLaMA-2, and most modern open-weight models follow Chinchilla-optimal data-to-parameter ratios rather than the older "scale parameters first" paradigm.

## Key Concepts

- **20 tokens per parameter** - Chinchilla's rule of thumb: train on ~20× more tokens than parameters for compute optimality
- **Equal scaling exponents** - `N_opt ∝ C^0.50`, `D_opt ∝ C^0.50`; model size and data grow at equal rates
- **Chinchilla vs Gopher** - 70B/1.4T tokens beat 280B/300B tokens with same compute; validated the revised laws
- **Undertrained LLMs** - GPT-3 (175B/300B), Gopher (280B/300B) used far too little data for their parameter counts
- **LLaMA application** - LLaMA-7B trained on 1T tokens (~143 tokens/param) following Chinchilla principles
- **Inference advantage** - Smaller, better-trained models are cheaper to serve than larger undertrained ones
- **IsoFLOP analysis** - Chinchilla methodology: fix compute, vary model size and data, find loss minimum
- **Practical impact** - Shifted industry from "bigger is better" to "better-trained at optimal size is better"

