---
title: PPO Reward Model
layout: default
---

# PPO Reward Model

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Preference Alignment](/06-sft-peft-preference-alignment/preference-alignment/) · **PPO Reward Model**

---

## Overview

The reward model (RM) in RLHF is a separate neural network trained to predict human preferences over response pairs. Given a prompt and two responses, the RM assigns higher scores to preferred responses. During PPO training, the RM provides the reward signal that guides policy optimization.

Reward models are typically initialized from the SFT model with a scalar value head replacing the language modeling head. Training uses pairwise ranking loss (Bradley-Terry or similar) on human-labeled preference datasets like Anthropic HH-RLHF.

Reward model quality is the bottleneck for RLHF: a flawed RM leads to reward hacking, where the policy exploits RM weaknesses rather than genuinely improving.

## Key Concepts

- **Scalar output** - single reward score for (prompt, response) pair
- **Pairwise training** - Bradley-Terry loss on (chosen, rejected) preference pairs
- **Value head** - replaces LM head; typically initialized from SFT model
- **Preference datasets** - Anthropic HH, OpenAI summarization preferences
- **Overoptimization** - policy can exploit RM beyond human preference (Goodhart's law)
- **RM size** - often same architecture as SFT model; can be smaller for efficiency
- **Evaluation** - accuracy on held-out preference pairs measures RM quality
- **Limitation** - RM may not generalize to out-of-distribution prompts

