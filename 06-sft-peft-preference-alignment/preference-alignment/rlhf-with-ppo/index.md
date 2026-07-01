---
title: RLHF with PPO
layout: default
---

# RLHF with PPO

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Preference Alignment](/06-sft-peft-preference-alignment/preference-alignment/) · **RLHF with PPO**

---

## Overview

RLHF with PPO (Proximal Policy Optimization) is the classic three-stage alignment pipeline: (1) SFT on demonstrations, (2) train a reward model on human preference comparisons, (3) fine-tune the SFT model with PPO using the reward model as signal.

PPO treats text generation as a reinforcement learning problem where the LLM is the policy, actions are token generations, and the reward model scores complete responses. A KL penalty keeps the policy close to the SFT reference to prevent reward hacking and capability degradation.

RLHF+PPO powered InstructGPT and early ChatGPT but is complex to implement, unstable to train, and requires training three models simultaneously. DPO and related methods have largely replaced PPO in research and production.

## Key Concepts

- **Three stages** - SFT → reward model training → PPO policy optimization
- **Reward model** - scores (prompt, response) pairs; trained on human preferences
- **PPO algorithm** - policy gradient method with clipped objective for stability
- **KL penalty** - penalizes deviation from SFT reference model distribution
- **Critic network** - value function estimating expected reward for variance reduction
- **Reward hacking** - model exploits reward model weaknesses without KL constraint
- **Complexity** - requires SFT model, reward model, critic, and reference model
- **Modern alternatives** - DPO, ORPO, GRPO simplify alignment without reward model

## Subtopics

- [PPO Reward Model](./ppo-reward-model/)
- [PPO Critic](./ppo-critic/)
- [PPO KL Penalty](./ppo-kl-penalty/)

