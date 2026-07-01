---
title: Pruning
layout: default
---

# Pruning

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Small Language Models](/10-small-language-models-distillation/small-language-models/) · **Pruning**

---

## Overview

Pruning removes redundant parameters from a trained language model to reduce size and inference cost. Unstructured pruning zeroes individual weights below a threshold; structured pruning removes entire neurons, attention heads, or layers-yielding actual speedups on standard hardware rather than just sparse matrices that still dense-compute.

For SLMs, pruning is less commonly the first compression step than distillation or quantization, because training a smaller model from scratch or via distillation often yields cleaner results than aggressively pruning a larger one. Post-training pruning suits scenarios where a fine-tuned model must shrink to meet deployment constraints without retraining from a smaller architecture.

Importance scoring methods-magnitude pruning, Taylor expansion, or movement pruning-identify which weights contribute least to loss. Iterative prune-and-fine-tune cycles recover accuracy lost after each pruning round. Target sparsity levels of 30–50% are often achievable with modest perplexity increase.

Pruning pairs well with quantization: a pruned-then-quantized model achieves compounding memory and latency reductions for edge deployment.

## Key Concepts

- **Unstructured vs structured pruning**: Individual weights vs whole components; only structured pruning guarantees speedup.
- **Magnitude pruning**: Remove weights with smallest absolute values-simple but effective baseline.
- **Iterative pruning**: Alternate pruning steps with fine-tuning to recover accuracy gradually.
- **Head and layer pruning**: Remove attention heads or transformer blocks for coarse compression.
- **Sparsity without speedup**: Unstructured sparsity needs specialized kernels to realize latency gains.
- **Lottery ticket hypothesis**: Some subnetworks train effectively from scratch, motivating pruning research.
- **Post-training application**: Prune after fine-tuning when architecture change is not feasible.
- **Combined with distillation**: Retrain pruned models on teacher outputs to restore lost capability.

