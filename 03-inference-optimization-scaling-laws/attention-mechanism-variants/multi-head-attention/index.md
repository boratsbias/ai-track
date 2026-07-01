---
title: Multi-Head Attention (MHA)
layout: default
---

# Multi-Head Attention (MHA)

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Attention Mechanism Variants](/03-inference-optimization-scaling-laws/attention-mechanism-variants/) · **Multi-Head Attention (MHA)**

---

## Overview

**Multi-Head Attention (MHA)** is the standard attention mechanism where each of the `H` attention heads has its own independent Q, K, and V projection matrices. This gives the model `H` separate attention patterns operating in parallel, each in a `d_k = d_model / H` dimensional subspace. The head outputs are concatenated and projected back to `d_model`.

MHA provides the richest representational capacity-each head can specialize in different types of relationships (syntactic, semantic, positional). However, it also has the largest **KV cache footprint** because every head stores separate K and V tensors. For LLaMA-7B with 32 heads, the KV cache stores 32 independent key and value vectors per token per layer.

MHA remains the default in many models but is being superseded by GQA and MQA in large-scale inference-focused models where KV cache memory is the binding constraint on throughput.

## Key Concepts

- **Independent QKV per head** - Each head has separate `W_Q`, `W_K`, `W_V` projection matrices
- **Full cache footprint** - KV cache size proportional to `num_heads`; largest among attention variants
- **Maximum expressiveness** - Each head learns independent attention patterns without sharing constraints
- **Original Transformer design** - The attention mechanism from Vaswani et al. (2017)
- **Head specialization** - Empirically, heads specialize in syntax, coreference, position, and rare patterns
- **Compute cost** - QKV projections scale linearly with number of heads
- **Production usage** - GPT-3, early LLaMA versions, and BERT all use standard MHA
- **Migration to GQA** - Modern models (LLaMA-2/3, Mistral) adopt GQA to reduce cache with minimal quality loss

