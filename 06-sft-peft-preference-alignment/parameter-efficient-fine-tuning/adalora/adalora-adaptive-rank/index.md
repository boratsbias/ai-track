---
title: AdaLoRA Adaptive Rank
layout: default
---

# AdaLoRA Adaptive Rank

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **AdaLoRA Adaptive Rank**

---

## Overview

AdaLoRA's adaptive rank mechanism starts with an initial rank budget and progressively prunes singular values based on importance scores computed from sensitivity analysis. Layers that need more adaptation retain higher effective rank; layers near convergence have rank reduced to zero.

Importance is measured using a sensitivity metric that combines the singular value magnitude with its gradient information. Components with low sensitivity scores are masked out at scheduled pruning steps during training.

The result is an uneven rank distribution: attention layers may retain rank 32 while later MLP layers drop to rank 4, reflecting where the task adaptation actually occurs.

## Key Concepts

- **Initial rank** - start with high rank; prune down during training
- **Sensitivity metric** - combines singular value magnitude with gradient signal
- **Scheduled pruning** - rank reduced at fixed intervals (e.g., every 100 steps)
- **Orthogonal regularization** - keeps P and Q matrices orthogonal during training
- **Target rank** - final desired average rank after pruning completes
- **Budget parameter** - `target_r` controls final rank; `init_r` sets starting rank
- **Layer heterogeneity** - different layers end with different effective ranks
- **Monitoring** - track rank distribution across layers to understand adaptation patterns

