---
title: Load Balancing
layout: default
---

# Load Balancing

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **Load Balancing**

---

## Overview

Load balancing is critical for MoE training efficiency. Without balancing, routers may collapse to always selecting the same few experts, leaving most experts untrained and wasting model capacity. This 'expert collapse' degrades both training efficiency and model quality.

The standard solution is an auxiliary load balancing loss added to the training objective. It penalizes uneven expert utilization by minimizing the coefficient of variation of expert assignment counts across tokens in a batch.

Switch Transformer introduced top-1 routing with capacity factors; modern models like Mixtral use top-2 routing with auxiliary load balancing loss and expert capacity limits to prevent overload.

## Key Concepts

- **Expert collapse** - router sends all tokens to few experts; others remain untrained
- **Auxiliary loss** - added to LM loss; penalizes uneven expert assignment distribution
- **Load balancing coefficient** - hyperparameter α controlling auxiliary loss weight
- **Capacity factor** - limit max tokens per expert per batch; excess tokens dropped
- **Importance score** - fraction of tokens routed to each expert in a batch
- **Switch Transformer** - top-1 routing with load balancing loss and capacity limits
- **Monitoring** - track per-expert utilization histograms during training
- **Token dropping** - when expert at capacity, drop token or route to next-best expert

