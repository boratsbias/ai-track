---
title: Architecture Deep Dive
layout: default
---

# Architecture Deep Dive

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **Architecture Deep Dive**

---

## Overview

A MoE transformer layer replaces the standard FFN with a router and N expert FFNs. The router computes gating scores from the input token representation, selects top-k experts, and the token is processed by each selected expert's FFN independently.

Expert FFNs typically have the same architecture as dense FFNs (gate/up/down projections in SwiGLU variants) but with smaller intermediate dimensions since there are many experts. The router is a learned linear layer mapping hidden states to expert scores.

MoE layers are interleaved with standard dense attention layers: typical pattern is every other FFN layer replaced with MoE (e.g., Mixtral uses MoE at layers 1,3,5,...,31).

## Key Concepts

- **Router/gate** - linear layer: hidden_dim → num_experts; softmax for scores
- **Top-k selection** - select k experts with highest gating scores per token
- **Expert FFN** - standard SwiGLU FFN with reduced intermediate size per expert
- **Output combination** - weighted sum of expert outputs using router weights
- **Interleaved placement** - MoE layers alternate with dense FFN layers in stack
- **Shared experts** - some designs use always-active shared experts plus routed ones
- **Token dropping** - when expert capacity exceeded, tokens dropped or rerouted
- **Auxiliary loss** - load balancing loss ensures even expert utilization

