---
title: Skipping SFT Entirely
layout: default
---

# Skipping SFT Entirely

[Home](/) · [Module 09](/09-reasoning-models/) · [Reasoning Models](/09-reasoning-models/reasoning-models/) · **Skipping SFT Entirely**

---

## Overview

Skipping supervised fine-tuning entirely means beginning reinforcement learning from a base language model without first teaching it reasoning format via labeled chain-of-thought examples. Conventional wisdom held that SFT was necessary to teach models how to structure long reasoning traces before RL could improve answer quality.

DeepSeek-R1-Zero challenged this assumption. With only outcome rewards on math problems and a capable base model, RL alone induced extended reasoning, self-correction, and exploration behaviors. The base model's general language skills plus verifiable rewards were sufficient for the policy to discover useful inference-time strategies.

Skipping SFT has practical appeal: human-written reasoning data is expensive, biased, and may cap model creativity by anchoring it to teacher styles. RL-only training lets the model explore reasoning paths humans never demonstrated. The tradeoff is instability, odd formatting, and harder alignment during early training.

Production systems often still use minimal cold-start SFT-small curated datasets to fix format and readability-while keeping the bulk of capability gains from RL. Skipping SFT entirely remains most valuable as a scientific demonstration of emergent reasoning under sparse rewards.

## Key Concepts

- **Conventional pipeline**: Pre-train → SFT on CoT → RL was the standard reasoning recipe.
- **RL-from-base hypothesis**: A strong base plus verifiable rewards may suffice for reasoning emergence.
- **Exploration requirement**: Without SFT anchors, RL needs sufficient rollout diversity and compute.
- **Format discovery**: Models must learn delimiters, answer boxing, and trace structure from reward alone.
- **Cold-start compromise**: Tiny SFT phases restore readability without full demonstration dependence.
- **Risk of reward hacking**: Sparse rewards can incentivize correct-looking but invalid reasoning shortcuts.
- **Annotation savings**: Eliminating large CoT datasets reduces cost and human bottleneck.
- **Research vs production**: RL-only works for benchmarks; polish often needs later SFT or distillation.

