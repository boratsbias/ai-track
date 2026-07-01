---
title: HuggingFace TRL
layout: default
---

# HuggingFace TRL

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **HuggingFace TRL**

---

## Overview

Hugging Face TRL (Transformer Reinforcement Learning) is the standard library for LLM alignment and fine-tuning, providing trainers for SFT, DPO, PPO, ORPO, GRPO, and reward model training. Built on Transformers and Accelerate, TRL integrates with PEFT for LoRA/QLoRA and supports multi-GPU training.

TRL trainers handle the complexity of preference optimization: DPOTrainer manages reference model loading, log-probability computation, and preference loss; SFTTrainer applies chat templates and loss masking automatically.

TRL is the foundation most higher-level frameworks (Axolotl, LLaMA-Factory, Unsloth) build upon, making it essential to understand for custom training workflows.

## Key Concepts

- **SFTTrainer** - supervised fine-tuning with chat template and loss masking
- **DPOTrainer** - direct preference optimization without reward model
- **PPOTrainer** - RLHF with PPO for reward-model-guided alignment
- **ORPOTrainer** - combined SFT + preference optimization in one stage
- **GRPOTrainer** - group relative policy optimization for reasoning models
- **PEFT integration** - LoRA, QLoRA configs passed directly to trainers
- **Accelerate backend** - multi-GPU, DeepSpeed, FSDP via Accelerate config
- **Reference docs** - huggingface.co/docs/trl for API reference and examples

## Subtopics

- [TRL SFT Trainer](./trl-sft/)
- [TRL DPO Trainer](./trl-dpo/)
- [TRL GRPO Trainer](./trl-grpo/)
- [TRL ORPO Trainer](./trl-orpo/)

