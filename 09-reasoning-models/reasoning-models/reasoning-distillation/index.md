---
title: Distillation
layout: default
---

# Distillation

[Home](/) · [Module 09](/09-reasoning-models/) · [Reasoning Models](/09-reasoning-models/reasoning-models/) · **Distillation**

---

## Overview

Reasoning distillation transfers the reasoning capabilities of a large, RL-trained teacher model into a smaller student that runs faster and cheaper at inference time. After a teacher produces long chain-of-thought traces on challenging prompts, those trajectories become supervised training data for a compact model.

Distillation is critical for deploying reasoning: frontier RL models may generate tens of thousands of thinking tokens per problem-prohibitively expensive for many applications. A distilled student learns to mimic the teacher's reasoning style and accuracy while often using shorter traces or smaller parameter counts.

The process typically involves sampling diverse prompts, filtering teacher outputs for correct final answers (and optionally high-quality reasoning), then SFT on the student. Some pipelines distill only final answers; others preserve full reasoning chains so the student also learns to think aloud.

Reasoning distillation differs from generic knowledge distillation because the target behavior is procedural-multi-step search and verification-not just factual recall or fluency. Data quality and prompt coverage dominate success more than architectural tricks.

## Key Concepts

- **Teacher-student gap**: Large RL models serve as teachers; smaller base models become students.
- **Trajectory filtering**: Keep rollouts with verified correct answers to avoid teaching errors.
- **Chain preservation**: Distilling full CoT traces teaches process, not just final responses.
- **Compute efficiency**: Students aim for similar benchmark scores at fraction of teacher cost.
- **Prompt diversity**: Broad task coverage prevents student overfitting to narrow teacher behaviors.
- **Reasoning compression**: Students may learn shorter effective traces than verbose teachers.
- **Deployment path**: Distillation is how R1-class reasoning reaches practical latency budgets.
- **Limitation**: Students rarely exceed teacher capability; they approximate upper-bound performance.

## Subtopics

- [Reasoning Without RL](./reasoning-without-rl/)

