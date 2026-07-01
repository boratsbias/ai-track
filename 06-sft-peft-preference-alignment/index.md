---
title: "Module 06: Supervised Fine-Tuning, Parameter-Efficient Methods & Preference Alignment"
layout: default
---

# Module 06: Supervised Fine-Tuning, Parameter-Efficient Methods & Preference Alignment

[Home](/) · **Module 06**

---

## Overview

Post-training transforms base models into useful assistants through three complementary techniques: supervised fine-tuning (SFT) for instruction following, parameter-efficient fine-tuning (PEFT) for resource-constrained adaptation, and preference alignment (DPO/RLHF) for human-aligned behavior.

This module covers the full post-training stack that production LLMs rely on after pre-training.

## Key Concepts

- Execute SFT as the foundational post-training stage for instruction following
- Apply LoRA, QLoRA, and advanced PEFT variants for efficient adaptation
- Explain the intrinsic dimensionality insight behind low-rank fine-tuning
- Implement preference alignment with DPO as a simpler alternative to RLHF
- Compare RLHF with PPO against direct preference optimization tradeoffs
- Design instruction, chat, and chain-of-thought fine-tuning datasets
- Select PEFT method and rank based on task complexity and compute budget

## Sections

- [Parameter-Efficient Fine-Tuning (PEFT)](./parameter-efficient-fine-tuning/)
- [Supervised Fine-Tuning (SFT)](./supervised-fine-tuning/)
- [Preference Alignment](./preference-alignment/)
