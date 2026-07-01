---
title: Preference Alignment
layout: default
---

# Preference Alignment

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Preference Alignment](/06-sft-peft-preference-alignment/preference-alignment/)

---

## Overview

SFT teaches models what to do, but not what humans prefer. Preference alignment closes this gap by training on ranked response pairs-either via RLHF with PPO or the simpler Direct Preference Optimization (DPO) objective.

Alignment is what makes models helpful, harmless, and honest in production deployments.

## Key Concepts

- Explain why SFT alone cannot capture nuanced human preferences
- Describe the RLHF pipeline: reward model training and PPO optimization
- Implement DPO as a direct, RL-free preference optimization method
- Compare RLHF/PPO and DPO on stability, compute cost, and alignment quality
- Design preference datasets with clear, consistent ranking criteria
- Detect and mitigate reward hacking in alignment training
- Evaluate aligned models for helpfulness, safety, and instruction adherence

## Topics

- [Why SFT alone is not enough](./why-sft-alone-not-enough/)
- [RLHF with PPO](./rlhf-with-ppo/)
- [DPO](./dpo/)
