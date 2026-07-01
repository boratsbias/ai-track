---
title: Tooling & Frameworks
layout: default
---

# Tooling & Frameworks

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/)

---

## Overview

The fine-tuning ecosystem offers many frameworks, each optimizing different tradeoffs: TRL for alignment, Unsloth for speed, Axolotl for configurability, LLaMA-Factory for unified workflows. Knowing the landscape saves weeks of tooling evaluation.

This section maps the major frameworks and cloud platforms for production fine-tuning workflows.

## Key Concepts

- Use HuggingFace TRL for SFT, DPO, and RLHF training pipelines
- Apply Unsloth for 2–5× faster LoRA fine-tuning with memory savings
- Configure Axolotl YAML-based training for reproducible experiments
- Run unified fine-tuning workflows with LLaMA-Factory
- Leverage Together AI and AWS SageMaker for managed training infrastructure
- Compare framework features: multi-GPU, quantization, dataset formats, alignment support
- Select tooling based on team expertise, model size, and deployment target

## Topics

- [HuggingFace TRL](./huggingface-trl/)
- [Unsloth](./unsloth/)
- [Axolotl](./axolotl/)
- [LLaMA-Factory](./llama-factory/)
- [Together AI](./together-ai/)
- [AWS SageMaker](./aws-sagemaker/)
