---
title: LoRA Target Modules
layout: default
---

# LoRA Target Modules

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **LoRA Target Modules**

---

## Overview

Target modules specify which linear layers in the transformer receive LoRA adapters. The standard configuration targets all four attention projection matrices (q_proj, k_proj, v_proj, o_proj) plus the MLP layers (gate_proj, up_proj, down_proj in Llama-style architectures).

Attention-only LoRA (q_proj and v_proj) was the original paper configuration and works well for many tasks with fewer parameters. Adding k_proj, o_proj, and MLP adapters increases capacity and often improves performance on complex tasks.

Some frameworks accept wildcards like `all-linear` to automatically target every linear layer. More targets means more trainable parameters-balance capacity against memory and overfitting.

## Key Concepts

- **Attention projections** - q_proj, k_proj, v_proj, o_proj in self-attention blocks
- **MLP/FFN layers** - gate_proj, up_proj, down_proj in feed-forward networks
- **Minimal config** - q_proj + v_proj only; fewer params, slightly lower quality
- **all-linear** - wildcard targeting every Linear module in the model
- **Embeddings/lm_head** - rarely targeted; high parameter cost, marginal benefit
- **Layer selection** - can target specific layers; usually all layers are adapted
- **Architecture-specific names** - module names differ between Llama, Mistral, GPT
- **Memory impact** - each additional target module adds r(d+k) trainable parameters

