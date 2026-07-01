---
title: The MoE Idea
layout: default
---

# The MoE Idea

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **The MoE Idea**

---

## Overview

The Mixture of Experts idea replaces dense feed-forward network (FFN) layers with multiple expert FFNs and a gating network that routes each token to a small subset of experts. A model with 128 experts of size 7B can have total capacity of 896B parameters while only computing ~14B per token.

The router (gating network) learns to send tokens to the most relevant experts based on token representations. Top-k routing (typically k=2) selects the k highest-scoring experts per token, and their outputs are weighted-averaged.

MoE enables scaling model capacity-memorization and specialization-without proportionally scaling inference cost, making trillion-parameter models practical.

## Key Concepts

- **Expert FFNs** - multiple independent feed-forward networks replace single dense FFN
- **Gating/router network** - learns to assign tokens to appropriate experts
- **Top-k routing** - each token processed by k experts (typically k=2)
- **Weighted combination** - expert outputs combined via router softmax weights
- **Sparse activation** - only k/N experts active per token; rest idle
- **Capacity scaling** - total params scale with expert count; compute scales with k
- **Specialization** - experts naturally specialize in different topics or patterns
- **Conditional computation** - compute budget depends on k, not total expert count

