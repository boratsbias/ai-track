---
title: DPO Direct Optimization
layout: default
---

# DPO Direct Optimization

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Preference Alignment](/06-sft-peft-preference-alignment/preference-alignment/) · **DPO Direct Optimization**

---

## Overview

DPO's direct optimization objective maximizes the log-likelihood ratio between chosen and rejected responses under the current policy, relative to a reference model. The loss function is derived from the Bradley-Terry preference model combined with the KL-constrained RLHF objective.

Mathematically, DPO loss for a preference pair is: -log σ(β · [log(π_θ(y_w|x)/π_ref(y_w|x)) - log(π_θ(y_l|x)/π_ref(y_l|x))]) where y_w is chosen, y_l is rejected, and β controls KL penalty strength.

Training looks like SFT but processes both chosen and rejected sequences, computing log-probabilities under both the trainable policy and frozen reference.

## Key Concepts

- **Closed-form derivation** - optimal RLHF policy expressed without reward model
- **Bradley-Terry model** - P(y_w ≻ y_l) = σ(r(y_w) - r(y_l)) underpins loss
- **Log-prob ratios** - policy improvement measured relative to reference model
- **Sigmoid loss** - classification-style loss over preference direction
- **Beta β** - temperature on log-prob differences; higher = stay closer to reference
- **Reference model** - frozen SFT checkpoint; provides baseline for comparison
- **Batch processing** - chosen and rejected concatenated in same forward pass
- **Convergence** - typically 1–3 epochs on preference dataset

