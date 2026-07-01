---
title: LLaMA-Factory
layout: default
---

# LLaMA-Factory

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **LLaMA-Factory**

---

## Overview

LLaMA-Factory is a unified fine-tuning framework with a Web UI (LLaMA Board) for no-code training configuration. It supports 100+ model architectures and training methods including SFT, DPO, PPO, ORPO, and KTO through a consistent interface.

The Web UI makes fine-tuning accessible to non-engineers: select model, upload dataset, configure LoRA settings, and launch training from a browser. Power users can use the CLI with equivalent YAML configuration.

LLaMA-Factory is particularly popular in the Chinese open-source community and supports Qwen, ChatGLM, Baichuan, and other non-Western model families extensively.

## Key Concepts

- **Web UI (LLaMA Board)** - browser-based training configuration and monitoring
- **100+ models** - Llama, Mistral, Qwen, ChatGLM, Gemma, Phi, and more
- **Training methods** - SFT, DPO, PPO, ORPO, KTO, RM training in one framework
- **CLI mode** - `llamafactory-cli train config.yaml` for scripted workflows
- **Dataset hub** - built-in dataset loading from Hugging Face and local files
- **Export** - merge LoRA and export to Hugging Face Hub or GGUF
- **Multi-GPU** - DeepSpeed and FSDP support for large model training
- **Accessibility** - lowers barrier to entry for fine-tuning experimentation

