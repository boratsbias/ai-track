---
title: MoE vs Dense
layout: default
---

# MoE vs Dense

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **MoE vs Dense**

---

## Overview

MoE and dense architectures represent different points on the capacity-vs-compute tradeoff curve. Dense models use all parameters for every token, maximizing parameter utilization but limiting total scale. MoE models maximize total capacity while keeping per-token compute manageable through sparse activation.

Empirically, MoE models outperform dense models of equivalent active parameter count on most benchmarks, and approach dense models with equivalent total parameters while using far less compute. The tradeoff is increased system complexity: load balancing, expert parallelism, and higher memory requirements.

The industry trend strongly favors MoE for models above ~70B total parameters, while dense models remain preferred for smaller deployments where simplicity matters.

## Key Concepts

- **Capacity vs compute** - MoE decouples total parameters from per-token FLOPs
- **Quality comparison** - MoE outperforms dense at same active param count
- **Memory tradeoff** - MoE requires all expert weights in memory regardless of activation
- **System complexity** - MoE adds routing, load balancing, and communication overhead
- **Training efficiency** - MoE training 30–70% efficient vs dense due to communication
- **Inference latency** - MoE latency ~ equivalent dense model with active param count
- **When dense wins** - small models (<7B), simplicity-critical deployments, edge devices
- **When MoE wins** - large-scale models, capability-per-dollar optimization, datacenter serving

## Subtopics

- [When to Use Each](./when-to-use-each/)

