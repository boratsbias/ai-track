---
title: Multi-Head Latent Attention (MLA)
layout: default
---

# Multi-Head Latent Attention (MLA)

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Attention Mechanism Variants](/03-inference-optimization-scaling-laws/attention-mechanism-variants/) · **Multi-Head Latent Attention (MLA)**

---

## Overview

**Multi-Head Latent Attention (MLA)**, introduced in DeepSeek-V2, compresses the KV cache by projecting keys and values into a low-dimensional **latent space** before caching. Instead of storing full-dimensional K and V vectors, MLA stores a compact latent representation and reconstructs full K/V at attention time via learned projection matrices.

This achieves cache compression beyond what GQA/MQA offers-DeepSeek-V2 reports up to 93% KV cache reduction compared to standard MHA while maintaining model quality. The latent dimension is typically much smaller than `num_heads × head_dim`, dramatically reducing memory per token.

MLA represents a fundamentally different approach to cache optimization: rather than sharing heads (GQA/MQA), it compresses the representation itself. This is especially impactful for very long context windows where KV cache dominates memory consumption.

## Key Concepts

- **Latent compression** - K and V projected to low-rank latent vectors before caching; decompressed at attention time
- **Low-rank projection** - Learned down-projection (`W_DK`, `W_DV`) and up-projection (`W_UK`, `W_UV`) matrices
- **93% cache reduction** - DeepSeek-V2 achieves near-MHA quality with dramatically smaller cache footprint
- **Decoupled RoPE** - Positional information handled separately from content compression in the latent space
- **Quality preservation** - Latent compression retains more information than head sharing (GQA/MQA)
- **Long context enabler** - Smaller cache per token allows much longer effective context lengths
- **DeepSeek-V2/V3** - Primary models using MLA; open-weight with competitive performance
- **Compute tradeoff** - Extra projection matrices add FLOPs at attention time; net savings from reduced memory I/O

