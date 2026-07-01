---
title: Together AI
layout: default
---

# Together AI

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **Together AI**

---

## Overview

Together AI provides cloud GPU infrastructure optimized for LLM fine-tuning and inference, with managed endpoints for popular open-source models and fine-tuning APIs that accept dataset uploads and return fine-tuned model endpoints.

Together's fine-tuning API supports LoRA fine-tuning on Llama, Mistral, and other models with minimal configuration: upload JSONL dataset, select base model, and receive a deployed endpoint. Pricing is per-token for inference and per-GPU-hour for fine-tuning.

Together also hosts the RedPajama dataset and provides open-source model inference at competitive rates, making it a full-stack option for teams without their own GPU infrastructure.

## Key Concepts

- **Managed fine-tuning** - upload dataset, select model, get deployed endpoint
- **LoRA fine-tuning API** - REST API for fine-tuning without managing GPUs
- **Model hosting** - inference endpoints for 100+ open-source models
- **RedPajama** - open-source training dataset maintained by Together AI
- **Serverless inference** - pay-per-token pricing for model API calls
- **Dedicated endpoints** - reserved GPU instances for production workloads
- **Pricing** - competitive with Replicate and Fireworks for open model inference
- **Use case** - teams without GPU infrastructure needing fine-tuning + deployment

