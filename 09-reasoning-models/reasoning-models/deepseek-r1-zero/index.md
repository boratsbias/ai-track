---
title: DeepSeek-R1-Zero
layout: default
---

# DeepSeek-R1-Zero

[Home](/) · [Module 09](/09-reasoning-models/) · [Reasoning Models](/09-reasoning-models/reasoning-models/) · **DeepSeek-R1-Zero**

---

## Overview

DeepSeek-R1-Zero is a reasoning-focused model trained with reinforcement learning directly on DeepSeek-V3-Base, deliberately skipping the supervised fine-tuning stage that most prior reasoning pipelines used. The experiment demonstrated that strong reasoning behaviors-including self-verification, reflection, and extended CoT-can emerge purely from outcome-based rewards.

Using Group Relative Policy Optimization (GRPO), R1-Zero was trained on math problems with rule-based reward: positive reward for correct boxed answers, penalties for wrong format or incorrect results. Without human reasoning demonstrations, the model developed its own thinking patterns, sometimes mixing English and Chinese in internal monologues.

R1-Zero achieved impressive benchmark scores but exhibited rough edges: poor readability, language mixing, and occasional unstable reasoning. These limitations motivated DeepSeek-R1, which adds a small cold-start SFT phase and further RL for polish. R1-Zero nonetheless proved a pivotal result: reasoning is not only imitable from human traces-it can be discovered through RL exploration.

The model name signals "zero" SFT-highlighting a minimalist training philosophy that prioritizes scalable RL over expensive human annotation of reasoning steps.

## Key Concepts

- **GRPO (Group Relative Policy Optimization)**: Compares rewards within rollout groups to estimate advantages without a separate critic.
- **No SFT stage**: Training starts RL directly from the base model, skipping reasoning demonstrations.
- **Rule-based rewards**: Verifiable math answers provide cheap, scalable training signal.
- **Emergent reflection**: Models learn to re-check work and revise answers without explicit supervision.
- **Language mixing**: Unconstrained RL can produce multilingual internal reasoning traces.
- **Readability gap**: Raw R1-Zero outputs are less user-friendly than SFT-polished successors.
- **Proof of concept**: Validates RL-only reasoning as research direction, not just production recipe.
- **Successor R1**: Adds cold-start SFT and multi-stage RL for deployment-ready behavior.

## Subtopics

- [Skipping SFT Entirely](./skipping-sft-entirely/)

