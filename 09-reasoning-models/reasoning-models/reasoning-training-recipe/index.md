---
title: The Training Recipe
layout: default
---

# The Training Recipe

[Home](/) · [Module 09](/09-reasoning-models/) · [Reasoning Models](/09-reasoning-models/reasoning-models/) · **The Training Recipe**

---

## Overview

Training a capable reasoning model typically follows a multi-stage recipe combining pre-training, supervised fine-tuning (SFT), and reinforcement learning (RL)-though recent work shows RL alone can suffice from a strong base. The recipe aims to teach both correct final answers and productive reasoning processes.

A common pipeline starts with a general-purpose base model, applies SFT on curated math, code, and logic datasets with detailed solutions, then runs RL with verifiable rewards (unit tests, symbolic checkers, exact match on numeric answers). Process supervision-rewarding individual reasoning steps-is optional and harder to scale but can improve faithfulness.

Key design choices include reward sparsity (only final answer vs intermediate steps), exploration temperature during rollouts, rejection sampling to build high-quality SFT sets from RL checkpoints, and compute budget for long context rollouts. Reasoning models also need inference-time configuration: max tokens, stop sequences, and parsing rules for extracting final answers from long traces.

The recipe is iterative: RL discovers novel strategies, humans or scripts filter good trajectories, SFT stabilizes behavior, and another RL round refines performance. DeepSeek-R1 and similar systems document variations of this loop.

## Key Concepts

- **Base model quality**: Strong general pre-training is prerequisite; RL rarely fixes a weak foundation.
- **SFT on reasoning data**: High-quality step-by-step demonstrations anchor format and basic skills.
- **RL with verifiable rewards**: Outcome rewards from code tests or math checkers enable scalable training.
- **Rejection sampling**: Keep rollouts with correct answers to build distilled SFT datasets.
- **Long-context rollouts**: Reasoning traces may span thousands of tokens during training.
- **KL regularization**: Prevents the policy from drifting too far from the reference model during RL.
- **Iterative refinement**: Alternate SFT and RL phases to stabilize and improve reasoning.
- **Evaluation harness**: Automated graders determine whether RL is actually improving reasoning.

