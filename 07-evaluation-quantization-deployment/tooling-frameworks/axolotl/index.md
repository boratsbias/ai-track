---
title: Axolotl
layout: default
---

# Axolotl

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **Axolotl**

---

## Overview

Axolotl is a YAML-configured fine-tuning framework that wraps Hugging Face TRL, PEFT, and Accelerate into reproducible training pipelines. Define your entire fine-tuning run in a single YAML file: model, dataset, LoRA config, training hyperparameters, and evaluation settings.

Axolotl supports SFT, DPO, ORPO, and RLHF training with extensive dataset format handling, chat template configuration, and multi-GPU training via DeepSpeed and FSDP. It is widely used in the open-source fine-tuning community.

The YAML-first approach makes experiments reproducible and easy to share: commit the config file to git and anyone can reproduce your training run.

## Key Concepts

- **YAML configuration** - entire training run defined in one config file
- **Training methods** - SFT, DPO, ORPO, PPO/RLHF supported out of the box
- **Dataset handling** - automatic chat template application and loss masking
- **Multi-GPU** - DeepSpeed ZeRO, FSDP for distributed training
- **LoRA/QLoRA** - full PEFT integration with all adapter types
- **Community configs** - shared YAML configs for popular model+dataset combinations
- **W&B integration** - Weights & Biases logging for experiment tracking
- **Reproducibility** - config file + git commit = fully reproducible training run

