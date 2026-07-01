---
title: Training MoE Models
layout: default
---

# Training MoE Models

[Home](/) · [Module 08](/08-mixture-of-experts/) · [Mixture of Experts](/08-mixture-of-experts/mixture-of-experts/) · **Training MoE Models**

---

## Overview

Training MoE models introduces challenges beyond dense model training: expert parallelism requires distributing experts across GPUs, load balancing must be maintained throughout training, and communication overhead from all-to-all token routing reduces training efficiency.

Expert parallelism assigns different experts to different GPUs. When a token routes to an expert on another GPU, an all-to-all communication step exchanges tokens between devices. This communication overhead limits MoE training efficiency to 30–70% of dense model throughput depending on configuration.

Frameworks like Megatron-LM, DeepSpeed-MoE, and Tutel provide optimized MoE training with efficient expert parallelism and load balancing.

## Key Concepts

- **Expert parallelism** - different experts on different GPUs; requires all-to-all comms
- **All-to-all communication** - tokens routed to remote experts via collective ops
- **Training efficiency** - 30–70% of equivalent dense model throughput due to comms overhead
- **Auxiliary loss tuning** - balance load balancing vs model quality during training
- **Megatron-LM** - NVIDIA framework with native MoE training support
- **DeepSpeed-MoE** - Microsoft's MoE training with optimized communication kernels
- **Gradient accumulation** - larger effective batch sizes help load balancing stability
- **Checkpointing** - MoE checkpoints much larger due to all expert weights

