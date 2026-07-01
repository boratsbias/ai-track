---
title: Grouped-Query Attention (GQA)
layout: default
---

# Grouped-Query Attention (GQA)

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [Attention Mechanism Variants](/03-inference-optimization-scaling-laws/attention-mechanism-variants/) · **Grouped-Query Attention (GQA)**

---

## Overview

**Grouped-Query Attention (GQA)** splits attention heads into groups, where heads within a group share the same K and V projections but maintain separate Q projections. With `G` groups and `H` total heads, each group has `H/G` query heads sharing one K/V pair. This provides a tunable tradeoff between MHA quality and MQA cache efficiency.

GQA was introduced by Ainslie et al. (2023) and adopted by LLaMA-2, Mistral, and most modern open-weight LLMs. A typical configuration uses 8 KV heads for 32 query heads (4:1 grouping), reducing KV cache by 4× while maintaining near-MHA quality. Models can be **uptrained** from MHA checkpoints by converting to GQA with a short continued training phase.

GQA has effectively become the standard attention pattern for production LLMs, offering the best balance of inference efficiency and model quality. The grouping ratio is a key hyperparameter tuned during architecture design.

## Key Concepts

- **Head grouping** - `num_kv_heads = num_heads / group_size`; each group shares one K/V projection
- **Tunable ratio** - Common configs: 32 Q heads / 8 KV heads (4:1) or 32/4 (8:1)
- **Cache savings** - Reduces KV cache by `num_heads / num_kv_heads` (e.g., 4× with 4:1 grouping)
- **Uptraining from MHA** - Convert existing MHA model to GQA with ~5% continued training compute
- **Near-MHA quality** - Perplexity within 0.1% of MHA at 4:1 grouping in LLaMA-2 experiments
- **LLaMA-2/3 standard** - Meta adopted GQA as default; 8 KV heads for 32 Q heads
- **Implementation** - K/V tensors shaped `[batch, num_kv_heads, seq, d_k]`; broadcast across group
- **vs MQA** - GQA with 1 group = MQA; GQA with num_heads groups = MHA; continuous spectrum

## Interview Questions

**Q: What is Grouped-Query Attention and why was it introduced?**
A: GQA splits attention heads into groups where heads within a group share the same K and V projections but keep separate Q projections. With 32 Q heads and 8 KV heads, you get 4:1 grouping. It was introduced to reduce KV cache memory during inference while maintaining near-MHA quality—a tunable middle ground between full MHA and MQA.

**Q: How does GQA compare to MHA and MQA?**
A: MHA gives each head its own K/V—best quality but largest cache. MQA shares one K/V across all heads—smallest cache but some quality loss. GQA is a spectrum: 1 group equals MQA, num_heads groups equals MHA. LLaMA-2 uses 8 KV heads for 32 Q heads (4:1), cutting cache by 4× with perplexity within 0.1% of MHA.

**Q: How do you convert an existing MHA model to GQA?**
A: You uptrain from the MHA checkpoint by restructuring K/V projections to the smaller num_kv_heads and running a short continued training phase—roughly 5% of original pre-training compute. The shared K/V heads learn to serve multiple Q heads. This is how LLaMA-2 was derived from MHA architectures.

**Q: When would you choose GQA over MHA for a new model architecture?**
A: For any production LLM where inference efficiency matters—which is virtually all of them. GQA is now the default for open-weight models like LLaMA, Mistral, and Qwen. The grouping ratio (typically 4:1 or 8:1) is tuned during architecture design based on the acceptable tradeoff between cache savings and quality.

