---
title: "Step 3: Training the Student"
layout: default
---

# Step 3: Training the Student

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **Step 3: Training the Student**

---

## Overview

Step 3 trains the student model on data generated in Step 1 using the architecture chosen in Step 2. Training typically combines supervised fine-tuning on teacher responses with optional KL divergence loss against teacher logits when available. Hyperparameters-learning rate, batch size, epochs, loss weighting-require tuning for the student scale.

Standard practices include low learning rates to avoid catastrophic forgetting of pre-trained knowledge, gradient accumulation for effective large batches on limited GPU memory, and early stopping based on validation loss. LoRA/QLoRA adapters offer parameter-efficient distillation when full fine-tuning is too expensive.

Evaluation during training compares student outputs to teacher outputs on held-out prompts-not just loss curves. Task-specific benchmarks (accuracy, BLEU, pass@k for code) quantify the student-teacher gap. Acceptable gap depends on deployment requirements; some applications tolerate 5% quality drop for 10× speedup.

Post-training compression (quantization, optional pruning) follows Step 3, with re-evaluation after each compression stage to ensure deployment readiness.

## Key Concepts

- **SFT on teacher data**: Primary training objective-minimize cross-entropy on teacher response tokens.
- **KL loss addition**: Optional logit matching when teacher logits are stored from Step 1.
- **Learning rate tuning**: Lower rates preserve pre-trained base; too high causes catastrophic forgetting.
- **LoRA distillation**: Parameter-efficient alternative when full fine-tune exceeds GPU budget.
- **Validation monitoring**: Track both loss and task metrics on held-out prompts during training.
- **Student-teacher gap**: Measure quality difference; define acceptable threshold before deployment.
- **Overfitting watch**: Small students memorize distillation data quickly; early stopping prevents this.
- **Post-train compression**: Quantize and benchmark after distillation before production release.

