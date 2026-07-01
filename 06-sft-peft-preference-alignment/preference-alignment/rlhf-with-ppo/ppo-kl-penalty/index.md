---
title: PPO KL Penalty
layout: default
---

# PPO KL Penalty

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Preference Alignment](/06-sft-peft-preference-alignment/preference-alignment/) · **PPO KL Penalty**

---

## Overview

The KL penalty in PPO-RLHF prevents the policy from diverging too far from the SFT reference model during reinforcement learning. Without it, the policy optimizes reward model scores in ways that exploit RM weaknesses-producing high-reward but nonsensical or degenerate text.

The KL divergence between the current policy π and reference policy π_ref is subtracted from the reward at each token: r_total = r_RM - β·KL(π || π_ref). The coefficient β controls the tradeoff between reward optimization and staying close to the SFT model.

Tuning β is critical: too low allows reward hacking and capability loss; too high prevents meaningful alignment improvement. Adaptive KL controllers adjust β dynamically.

## Key Concepts

- **KL divergence** - measures how far policy has drifted from SFT reference
- **Penalty term** - β·KL subtracted from reward model score at each token
- **Beta β** - coefficient controlling KL penalty strength; typically 0.01–0.2
- **Reward hacking prevention** - stops policy from exploiting RM artifacts
- **Capability preservation** - keeps general language modeling ability intact
- **Adaptive KL** - automatically adjust β to maintain target KL level
- **Reference model** - frozen SFT checkpoint used for KL computation
- **DPO connection** - DPO implicitly constrains KL via the β parameter in its loss

