---
title: "Module 10: Small Language Models & Knowledge Distillation"
layout: default
---

# Module 10: Small Language Models & Knowledge Distillation

[Home](/) · **Module 10**

---

## Overview

Not every deployment needs a 70B parameter model. Small Language Models (SLMs) deliver strong task-specific performance at a fraction of the compute cost, often enhanced by knowledge distillation from larger teachers.

This module covers SLM design philosophy, training from scratch, fine-tuning strategies, and distillation techniques for compressing model capabilities.

## Key Concepts

- Define SLMs and articulate their role in edge, mobile, and cost-sensitive deployments
- Explain the SLM design philosophy: task specialization over general capability
- Train SLMs from scratch with architecture and data choices optimized for size
- Fine-tune SLMs for domain-specific tasks with limited compute
- Apply knowledge distillation to transfer teacher model capabilities to students
- Compare hard-label vs soft-label distillation and temperature scaling effects
- Evaluate the accuracy-latency-cost tradeoff of SLMs vs larger models

## Sections

- [Small Language Models](./small-language-models/)
- [Knowledge Distillation](./knowledge-distillation/)
