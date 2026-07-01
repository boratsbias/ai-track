---
title: "Step 1: Teacher Data Generation"
layout: default
---

# Step 1: Teacher Data Generation

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **Step 1: Teacher Data Generation**

---

## Overview

Step 1 of a distillation pipeline generates training data from the teacher model. This involves selecting a diverse prompt set covering target tasks, running batch inference through the teacher, and storing input-output pairs (and optionally logits or hidden states) for student training.

Prompt design determines student capability boundaries: if distillation data covers only customer support dialogues, the student excels at support but not coding. Coverage should mirror production use cases. Prompt sources include existing user logs (redacted), synthetic prompt generation, and curated benchmark inputs.

Quality filtering is essential-teachers hallucinate and err. Automated verification (unit tests for code, exact match for math), human spot-checks, and confidence thresholds remove bad examples before they teach the student incorrect behavior. Rejection sampling keeps only high-quality teacher trajectories.

Teacher versioning matters: regenerating data when upgrading from GPT-4 to a newer teacher requires retraining the student. Store metadata linking each distillation batch to its teacher checkpoint and generation parameters.

## Key Concepts

- **Prompt diversity**: Cover all target tasks, formats, and difficulty levels in generation set.
- **Batch inference**: Efficient teacher serving via API batching or local GPU clusters.
- **Output storage**: Save text responses; optionally logits and hidden states for advanced distillation.
- **Quality filtering**: Remove incorrect, hallucinated, or off-format teacher outputs before training.
- **Rejection sampling**: Keep only verified-correct responses, especially for reasoning distillation.
- **Chain-of-thought inclusion**: Store full reasoning traces when teaching procedural knowledge.
- **Dataset versioning**: Track teacher model, temperature, and prompt set for reproducibility.
- **Cost estimation**: Teacher inference cost scales linearly with prompt count and output length.

