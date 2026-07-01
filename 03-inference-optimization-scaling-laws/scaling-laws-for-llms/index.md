---
title: Scaling Laws for LLMs
layout: default
---

# Scaling Laws for LLMs

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Scaling Laws for LLMs](/03-inference-optimization-scaling-laws/scaling-laws-for-llms/)

---

## Overview

Scaling laws describe predictable relationships between model size, dataset size, compute budget, and downstream performance. These empirical findings guide billion-dollar training decisions and help practitioners allocate limited compute optimally.

This section covers the original Kaplan scaling laws, Chinchilla's compute-optimal revision, and practical implications for training and fine-tuning budgets.

## Key Concepts

- State the core scaling law relationship between loss, model size, and data
- Apply Kaplan et al. scaling laws to estimate performance from compute budget
- Explain Chinchilla's finding that models are typically under-trained
- Calculate compute-optimal model size and token count for a fixed FLOPs budget
- Use scaling laws to decide between larger models vs more training data
- Connect scaling law insights to fine-tuning and continued pre-training decisions
- Interpret scaling trends for planning inference cost vs capability tradeoffs

## Topics

- [Scaling Laws for Neural Language Models](./scaling-laws-neural-language-models/)
- [Training Compute-Optimal Large Language Models](./training-compute-optimal-llms/)
- [Chinchilla Scaling Laws](./chinchilla-scaling-laws/)
