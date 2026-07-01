---
title: Hard Labels vs Soft Labels
layout: default
---

# Hard Labels vs Soft Labels

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **Hard Labels vs Soft Labels**

---

## Overview

Hard labels assign a single correct class or token with probability 1; all other options receive probability 0. Soft labels come from a teacher's output distribution, assigning real-valued probabilities across all options- including significant mass on plausible alternatives. Distillation's key insight is that soft labels carry more information per example than hard labels.

Consider classifying digits: a hard label "7" tells the student nothing about similarity to "1"; a soft label might assign 0.85 to "7", 0.10 to "1", and 0.05 elsewhere-teaching the student about visual ambiguity. In language modeling, soft next-token distributions convey syntactic and semantic alternatives the teacher considered.

Training exclusively on hard labels limits the student to the training dataset's annotation granularity. Training on soft labels lets the student inherit the teacher's nuanced decision surface, often improving generalization and calibration even when the student never sees the teacher's raw weights.

Practical LLM distillation often uses both: hard labels from verified correct teacher responses plus soft KL loss against teacher logits when logit access is available.

## Key Concepts

- **Hard labels**: One-hot targets from ground truth-sparse, low information per training example.
- **Soft labels**: Teacher probability vectors-dense, encode inter-class or inter-token relationships.
- **Information density**: Soft labels pack more transferable knowledge into each training sample.
- **Label smoothing**: Related technique adding soft mass to hard labels as regularization without a teacher.
- **LLM response distillation**: Using teacher text as hard targets-simple but discards distributional knowledge.
- **Logit-level distillation**: KL divergence on full vocabulary distributions preserves maximum teacher signal.
- **Hybrid loss**: Combine hard label cross-entropy with soft KL term for stability and richness.
- **Calibration benefit**: Students trained on soft labels often produce better-calibrated confidence scores.

