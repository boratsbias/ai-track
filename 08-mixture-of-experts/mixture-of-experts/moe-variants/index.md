---
title: MoE Variants
layout: default
---

# MoE Variants

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **MoE Variants**

---

## Overview

MoE architectures have evolved through several variants addressing routing quality, load balancing, and training stability. Key variants include Switch Transformer (top-1 routing), GShard (top-2 with capacity limits), Mixtral (top-2 with auxiliary loss), and DeepSeek-MoE (shared + routed experts).

Recent innovations include DeepSeek-V2/V3's fine-grained expert segmentation (many small experts vs few large ones), shared expert designs where some experts always activate, and learned routing with noise injection for training stability.

Each variant makes different tradeoffs between routing complexity, load balancing, expert specialization, and inference efficiency.

## Key Concepts

- **Switch Transformer** - top-1 routing; simplest; higher expert collapse risk
- **GShard** - top-2 routing with capacity factor; used in early Google MoE models
- **Mixtral** - top-2 with auxiliary load balancing; popular open-source MoE
- **DeepSeek-MoE** - shared experts always active + routed experts for specialization
- **Fine-grained experts** - many small experts (256+) vs few large ones (8–16)
- **Expert choice routing** - experts choose tokens instead of tokens choosing experts
- **Soft MoE** - continuous routing weights instead of hard top-k selection
- **MoE + MLA** - combine MoE FFN with Multi-head Latent Attention (DeepSeek-V2)

