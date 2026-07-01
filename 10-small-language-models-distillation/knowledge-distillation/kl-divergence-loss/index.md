---
title: The KL Divergence Loss
layout: default
---

# The KL Divergence Loss

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **The KL Divergence Loss**

---

## Overview

The KL divergence loss measures how one probability distribution diverges from another-making it the natural objective for knowledge distillation. The student is trained to minimize KL(teacher || student) on soft targets, pulling the student's output distribution toward the teacher's at each training step.

For language models, KL divergence is computed over the vocabulary dimension at each token position, often averaged across sequence length and batch. Combined with a weighted cross-entropy term on hard labels, the hybrid loss balances learning ground truth with mimicking teacher uncertainty: L = α · KL(p_teacher || p_student) + (1-α) · CE(y, p_student).

KL is asymmetric: KL(P||Q) penalizes student mass where teacher has none differently from teacher mass where student has none. Distillation typically uses forward KL or reverse KL depending on formulation; Hinton's original uses cross-entropy with soft targets, equivalent to forward KL plus constant.

Numerical stability matters at LLM vocabulary scale (50k–150k tokens): log-softmax plus KL divergence implementations avoid underflow. Temperature scaling applies before KL computation to control distribution softness.

## Key Concepts

- **KL divergence definition**: D_KL(P||Q) measures information lost when Q approximates P.
- **Token-level application**: Per-position KL over vocabulary, averaged across sequence and batch.
- **Hybrid loss**: Weighted sum of KL distillation loss and hard-label cross-entropy.
- **Asymmetry**: Forward vs reverse KL emphasize different mismatch modes; choice affects student behavior.
- **Cross-entropy equivalence**: Soft-target cross-entropy equals forward KL plus teacher entropy constant.
- **Alpha weighting**: Hyperparameter balancing distillation signal vs ground-truth supervision.
- **Numerical stability**: Log-space computation essential for large vocabulary softmax.
- **Temperature interaction**: Apply T scaling to teacher logits before KL computation during training.

