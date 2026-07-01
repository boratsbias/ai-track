---
title: Multimodal LLMs
layout: default
---

# Multimodal LLMs

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Multimodal RAG](/18-vector-quantization-multimodal-rag/multimodal-rag/) · **Multimodal LLMs**

---

## Overview

Multimodal LLMs (MLLMs) process and generate content across text, images, audio, and video in a unified architecture. Models like GPT-4V, Gemini, Claude, and LLaVA accept interleaved multimodal inputs and produce text outputs, making them the generation backbone for multimodal RAG systems where retrieved content includes images, charts, and diagrams.

In multimodal RAG, the MLLM receives retrieved text chunks alongside relevant images or page renders and synthesizes answers that reference both modalities. Unlike text-only RAG where the LLM never sees original visuals, multimodal RAG preserves the information in charts, diagrams, and formatted tables that text extraction loses.

MLLM selection for RAG depends on context window size (to accommodate retrieved images), vision understanding quality, cost per token, and latency. Production systems must handle image encoding, token budgeting for visual tokens, and fallback strategies when the MLLM cannot interpret a particular visual element.



## Key Concepts

- **Interleaved multimodal input**: MLLMs accept text and images in a single conversation turn
- **Visual token encoding**: Images converted to token sequences that consume context window budget
- **GPT-4V / Gemini / Claude Vision**: Leading MLLMs used as generation backends in multimodal RAG
- **Retrieved image context**: Passing retrieved page images or figures directly to the MLLM alongside text
- **Visual reasoning**: MLLMs interpreting charts, diagrams, and tables that text extraction cannot capture
- **Context window budgeting**: Balancing text chunks and image tokens within the MLLM's context limit
- **Image resolution trade-offs**: Higher resolution captures detail but consumes more visual tokens
- **Fallback strategies**: Text-only generation when images cannot be interpreted or exceed context limits


