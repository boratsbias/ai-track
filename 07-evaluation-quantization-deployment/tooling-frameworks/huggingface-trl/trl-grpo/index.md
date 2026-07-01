---
title: TRL GRPO Trainer
layout: default
---

# TRL GRPO Trainer

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **TRL GRPO Trainer**

---

## Overview

GRPOTrainer implements Group Relative Policy Optimization, used to train reasoning models like DeepSeek-R1 by generating multiple completions per prompt and optimizing based on relative rewards within each group. GRPO eliminates the need for a critic network used in PPO.

For each prompt, the model generates G completions. Rewards (from rule-based verifiers, code execution, or LLM judges) are computed for each completion. GRPO normalizes rewards within the group and updates the policy to increase probability of above-average completions.

GRPO is particularly effective for math and coding tasks where verifiable rewards (exact answer match, code test passing) provide reliable training signal.

## Key Concepts

- **Group sampling** - generate G completions per prompt for reward comparison
- **Relative rewards** - normalize rewards within group; no absolute reward model needed
- **No critic** - eliminates value function network required by PPO
- **Verifiable rewards** - math answer checking, code unit test execution
- **DeepSeek-R1** - GRPO used to train DeepSeek's reasoning-focused models
- **Rule-based rewards** - format compliance, answer correctness, code execution
- **KL penalty** - included to prevent policy drift from reference model
- **Use case** - reasoning model training where automated verification is possible

