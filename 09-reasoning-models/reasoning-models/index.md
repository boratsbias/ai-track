---
title: Reasoning Models
layout: default
---

# Reasoning Models

[Home](/) · [Module 09](/09-reasoning-models/) · [Reasoning Models](/09-reasoning-models/reasoning-models/)

---

## Overview

Reasoning models allocate extra compute at inference time to think through problems step by step. Their training often relies on reinforcement learning with outcome-based rewards rather than imitating human reasoning traces.

This section covers the definition, training recipe, landmark models, and distillation strategies for reasoning-capable LLMs.

## Key Concepts

- Characterize reasoning models by extended inference-time computation and self-correction
- Apply chain-of-thought prompting to elicit step-by-step reasoning in LLMs
- Describe the RL training recipe: reward design, policy optimization, emergent reasoning
- Analyze DeepSeek-R1-Zero's pure RL approach to reasoning without SFT CoT data
- Distill reasoning behavior from large RL-trained models into efficient student models
- Measure reasoning quality with verifiable benchmarks (MATH, GSM8K, HumanEval)
- Integrate reasoning models into multi-step agent workflows

## Topics

- [What Is a Reasoning Model?](./what-is-reasoning-model/)
- [Chain-of-Thought](./chain-of-thought/)
- [The Training Recipe](./reasoning-training-recipe/)
- [DeepSeek-R1-Zero](./deepseek-r1-zero/)
- [Distillation](./reasoning-distillation/)
