---
title: Production MoE Models
layout: default
---

# Production MoE Models

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **Production MoE Models**

---

## Overview

Production MoE models demonstrate the architecture's viability at scale. Mixtral 8x7B and 8x22B from Mistral AI are the most widely deployed open MoE models. DeepSeek-V2 and V3 use MoE at trillion-parameter scale with innovative routing and shared expert designs.

Google's Switch Transformer (1.6T parameters) and GLaM (1.2T parameters) pioneered large-scale MoE training. GPT-4 is widely believed to use MoE architecture though OpenAI has not confirmed details.

Production MoE models consistently show that sparse activation enables better capability-per-compute than equivalent dense models, validating MoE as the dominant scaling approach for next-generation LLMs.

## Key Concepts

- **Mixtral 8x7B** - 47B total, 13B active; 8 experts, top-2 routing; Apache 2.0 license
- **Mixtral 8x22B** - 141B total, 39B active; state-of-art open MoE at release
- **DeepSeek-V2** - 236B total MoE with Multi-head Latent Attention and shared experts
- **DeepSeek-V3** - 671B total; trained for $5.5M using optimized MoE training
- **Switch Transformer** - Google's 1.6T parameter MoE; top-1 routing pioneer
- **GLaM** - Google 1.2T MoE; 7× better energy efficiency vs GPT-3 on same tasks
- **GPT-4 (rumored)** - widely believed to be 8×220B MoE architecture
- **Trend** - major labs shifting from dense to MoE for next-generation models

