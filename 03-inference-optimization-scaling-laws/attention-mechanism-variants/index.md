---
title: Attention Mechanism Variants
layout: default
---

# Attention Mechanism Variants

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Attention Mechanism Variants](/03-inference-optimization-scaling-laws/attention-mechanism-variants/)

---

## Overview

Standard multi-head attention (MHA) is accurate but memory-heavy at inference time. This section surveys attention variants-MQA, GQA, MLA-that reduce KV cache footprint while preserving quality, plus serving systems like vLLM that manage cache at scale.

Choosing the right attention architecture directly impacts tokens-per-second and concurrent user capacity.

## Key Concepts

- Compare MHA, MQA, GQA, and MLA in terms of KV cache size and quality
- Explain grouped-query attention as a practical MHA-to-MQA interpolation
- Understand multi-head latent attention compression in models like DeepSeek
- Apply PagedAttention for non-contiguous KV cache memory management
- Configure vLLM for high-throughput batched inference serving
- Select attention variants based on latency, throughput, and model size constraints
- Evaluate quality degradation when reducing KV head count

## Topics

- [Multi-Head Attention (MHA)](./multi-head-attention/)
- [Multi-Query Attention (MQA)](./multi-query-attention/)
- [Grouped-Query Attention (GQA)](./grouped-query-attention/)
- [Multi-Head Latent Attention (MLA)](./multi-head-latent-attention/)
- [PagedAttention](./paged-attention/)
- [vLLM](./vllm/)
