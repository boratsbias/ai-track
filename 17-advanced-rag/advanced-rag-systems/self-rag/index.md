---
title: Self RAG
layout: default
---

# Self RAG

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Self RAG**

---

## Overview

Self-RAG (Self-Reflective Retrieval-Augmented Generation) introduces reflection tokens that allow the LLM to critique its own retrieval and generation decisions at inference time. Instead of always retrieving and always generating, the model learns to decide when retrieval is needed, whether retrieved passages are relevant, and whether its generated answer is supported by evidence.

The Self-RAG framework trains the model to emit special tokens such as [Retrieve], [IsRel], [IsSup], and [IsUse] during generation. When the model outputs [Retrieve], the system fetches documents and continues generation with the new context. After generating, the model self-evaluates relevance, support, and utility, enabling adaptive control over the retrieval-generation loop without external orchestration logic.

This approach reduces unnecessary retrievals (saving latency and cost), filters out irrelevant context before it pollutes the prompt, and provides built-in hallucination detection through support verification. Self-RAG is particularly effective in mixed workloads where some queries need retrieval and others can be answered from parametric knowledge alone.



## Key Concepts

- **Reflection tokens**: Special tokens signaling retrieval, relevance, support, and utility decisions
- **Adaptive retrieval**: Model decides per-query whether to retrieve or rely on parametric knowledge
- **Relevance critique**: Model evaluates whether each retrieved passage is actually relevant
- **Groundedness verification**: Model checks whether generated claims are supported by evidence
- **Utility scoring**: Model rates whether the overall response is useful to the user
- **Training with critique data**: Fine-tuning on data with retrieval decisions and self-evaluation labels
- **Inference-time control**: Beam search over reflection token sequences for retrieval-generation trade-offs
- **Reduced hallucination**: Self-verification catches unsupported claims before they reach the user

## Interview Questions

**Q: What problem does Self-RAG solve that vanilla RAG does not?**
A: Vanilla RAG always retrieves and always generates, even when retrieval is unnecessary or retrieved passages are irrelevant. Self-RAG trains the model to decide when to retrieve, whether passages are relevant, and whether its answer is supported by evidence. This adaptive control reduces wasted retrieval calls, filters noisy context, and catches hallucinations through self-verification.

**Q: What are reflection tokens and how do they work at inference time?**
A: Reflection tokens like [Retrieve], [IsRel], [IsSup], and [IsUse] are special tokens the model learns to emit during generation. When the model outputs [Retrieve], the system fetches documents and continues generation with new context. After generating, the model self-evaluates relevance, groundedness, and utility—enabling the retrieval-generation loop to adapt without external orchestration logic.

**Q: How is Self-RAG trained differently from standard RAG fine-tuning?**
A: Self-RAG requires training data with labeled retrieval decisions and self-evaluation signals—not just query-answer pairs. The model is fine-tuned to produce reflection tokens alongside its generated text, learning when retrieval helps and how to critique its own outputs. Inference uses beam search over reflection token sequences to balance retrieval quality against generation quality.

**Q: When is Self-RAG particularly valuable?**
A: Self-RAG shines in mixed workloads where some queries need external knowledge and others can be answered from the model's parametric memory alone. It is especially useful when unnecessary retrieval adds latency and cost, or when irrelevant retrieved context frequently causes hallucinations. The built-in support verification also helps in high-stakes domains where answer groundedness is critical.

