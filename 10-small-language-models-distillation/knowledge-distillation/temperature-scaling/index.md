---
title: Temperature Scaling
layout: default
---

# Temperature Scaling

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **Temperature Scaling**

---

## Overview

Temperature scaling modifies the teacher's output probability distribution before distillation by dividing logits by a temperature parameter T. Higher T (>1) produces softer, more uniform distributions; lower T (<1) sharpens predictions toward the argmax. In distillation, elevated temperature during training exposes the teacher's dark knowledge-relative likelihoods among wrong answers that low-temperature distributions hide.

Hinton's original formulation trains the student on soft targets computed at high T while evaluating at T=1. The scaling factor requires multiplying distillation loss by T² to maintain balanced gradient magnitudes across temperatures-a detail often omitted but important for stable training.

For language model distillation, temperature applies to next-token distributions over the vocabulary. High T spreads probability mass across plausible alternative tokens, teaching the student about the teacher's uncertainty and stylistic preferences beyond the single highest-probability token.

Temperature is a hyperparameter to tune: too high and soft labels become uninformative noise; too low and distillation reduces to near-hard-label training, losing the benefit of soft supervision.

## Key Concepts

- **Temperature parameter T**: Divides logits before softmax; T>1 softens, T<1 sharpens distributions.
- **Dark knowledge exposure**: High T reveals teacher preferences among incorrect options.
- **T² scaling**: Multiply distillation loss by T² to balance gradient scale at elevated temperatures.
- **Training vs inference temperature**: Distillation often uses high T for training, T=1 for evaluation.
- **Optimal T range**: Typically 2–20 for classification; language models require task-specific tuning.
- **Softmax sharpening**: Low T approaches one-hot distributions, approaching hard-label behavior.
- **Interaction with KL loss**: Temperature directly affects KL divergence magnitude between teacher and student.
- **Vocabulary scale**: Large LLM vocabularies may need different T than small classification heads.

