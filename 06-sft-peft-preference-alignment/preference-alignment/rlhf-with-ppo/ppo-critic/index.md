---
title: PPO Critic
layout: default
---

# PPO Critic

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Preference Alignment](/06-sft-peft-preference-alignment/preference-alignment/) · **PPO Critic**

---

## Overview

The critic (value function) in PPO estimates the expected cumulative reward from a given state (partially generated sequence). It reduces variance in policy gradient estimates by providing a baseline, enabling more stable and sample-efficient training.

The critic is typically a separate model sharing the SFT model's backbone with its own value head. It is trained to predict the reward model's score for completed responses, conditioned on the prompt and partial generation.

Advantage estimation (GAE-Generalized Advantage Estimation) combines critic predictions with actual rewards to compute how much better or worse each action was compared to the critic's expectation.

## Key Concepts

- **Value function V(s)** - estimates expected total reward from current state
- **Variance reduction** - critic baseline stabilizes policy gradient updates
- **Shared backbone** - often same transformer as policy with separate value head
- **GAE** - Generalized Advantage Estimation balances bias and variance
- **Advantage A(s,a)** - how much better action a was vs critic expectation
- **Training** - critic updated via regression to actual episode returns
- **Memory cost** - fourth model in memory alongside policy, reference, and reward
- **Modern simplification** - DPO eliminates need for critic entirely

