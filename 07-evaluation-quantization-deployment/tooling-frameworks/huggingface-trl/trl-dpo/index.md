---
title: TRL DPO Trainer
layout: default
---

# TRL DPO Trainer

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **TRL DPO Trainer**

---

## Overview

DPOTrainer implements Direct Preference Optimization for aligning models to human preferences without a reward model. It loads a reference model (frozen SFT checkpoint), processes preference triplets, and optimizes the policy using the DPO loss function.

Configure DPOTrainer with a preference dataset containing prompt, chosen, and rejected columns. Key hyperparameters include beta (KL penalty strength, typically 0.1–0.5), learning rate (often lower than SFT, 5e-7 to 5e-6), and max sequence length.

DPOTrainer supports PEFT LoRA adapters, allowing alignment fine-tuning with minimal memory overhead on the reference model side.

## Key Concepts

- **DPOConfig** - beta, max_length, max_prompt_length, loss type configuration
- **Preference dataset** - requires prompt, chosen, rejected columns
- **Reference model** - frozen SFT checkpoint; auto-loaded or specified explicitly
- **Beta parameter** - KL penalty strength; 0.1 default; tune 0.01–0.5
- **Lower learning rate** - typically 5e-7 to 5e-6; less than SFT learning rate
- **PEFT support** - LoRA adapters on policy; reference model can use LoRA too
- **Loss types** - sigmoid (standard), hinge, IPO, KTO_pair variants available
- **Evaluation** - compute reward accuracy on held-out preference pairs during training

