---
title: When to Use Each
layout: default
---

# When to Use Each

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **When to Use Each**

---

## Overview

Choose dense models when deployment simplicity, edge inference, or small model size is priority. Dense models have predictable memory and compute requirements, simpler training pipelines, and broader framework support for fine-tuning and quantization.

Choose MoE when maximizing capability within a fixed inference compute budget, serving at datacenter scale, or training models above 70B total parameters. MoE's sparse activation provides better quality-per-FLOP for large models.

For fine-tuning, dense models are simpler to adapt with standard LoRA/QLoRA. MoE fine-tuning requires expert-aware training frameworks and careful load balancing, though PEFT methods are being adapted for MoE architectures.

## Key Concepts

- **Use dense for** - edge deployment, <7B models, simple fine-tuning, limited GPU memory
- **Use MoE for** - datacenter serving, >70B capability needs, fixed compute budget
- **Fine-tuning** - dense models easier to fine-tune with standard LoRA/QLoRA tools
- **MoE fine-tuning** - requires expert-aware frameworks; load balancing during adaptation
- **Memory constraints** - MoE needs all experts in memory; dense needs only active params
- **Latency requirements** - dense models have predictable latency; MoE varies with routing
- **Quantization** - dense models have mature GPTQ/AWQ support; MoE quantization evolving
- **Hybrid approach** - use dense for specialized tasks, MoE for general capability backbone

## Interview Questions

**Q: When should you choose a dense model over MoE?**
A: Choose dense when deployment simplicity, edge inference, or small model size is the priority. Dense models have predictable memory and compute requirements, simpler training pipelines, and broader framework support for fine-tuning and quantization. They are the right choice for models under 7B parameters, edge deployment, or when you need straightforward LoRA/QLoRA fine-tuning.

**Q: When does MoE become the better architectural choice?**
A: MoE excels when you need maximum capability within a fixed inference compute budget, especially for models above 70B total parameters. Sparse activation means only a subset of experts run per token, giving better quality-per-FLOP than an equivalently sized dense model. It is ideal for datacenter-scale serving where you can afford to keep all experts in GPU memory.

**Q: What are the fine-tuning trade-offs between dense and MoE models?**
A: Dense models are straightforward to fine-tune with standard LoRA and QLoRA tools that work out of the box. MoE fine-tuning requires expert-aware training frameworks and careful load balancing to avoid routing collapse during adaptation. PEFT methods are being adapted for MoE, but the tooling maturity lags behind dense models significantly.

**Q: How do memory and latency characteristics differ between dense and MoE?**
A: Dense models load only their active parameters, giving predictable and consistent latency per token. MoE models must keep all experts in memory even though only a few activate per forward pass, increasing memory requirements. Routing also introduces latency variance since different tokens may activate different expert subsets. Quantization support is more mature for dense models with established GPTQ and AWQ tooling.

