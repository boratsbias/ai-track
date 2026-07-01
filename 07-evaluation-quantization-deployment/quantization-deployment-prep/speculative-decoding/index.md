---
title: "Speculative Decoding & Inference"
layout: default
---

# Speculative Decoding & Inference

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **Speculative Decoding & Inference**

---

## Overview

Speculative decoding accelerates LLM inference by using a small draft model to propose multiple tokens, then verifying them in parallel with the target model. Accepted tokens advance without sequential generation, reducing latency per output token.

The draft model (often 10× smaller) generates K candidate tokens autoregressively. The target model evaluates all K tokens in a single parallel forward pass. Tokens matching the target model's distribution are accepted; rejected tokens trigger re-generation from the rejection point.

Speculative decoding provides 2–3× speedup with zero quality loss when draft and target models align well. vLLM and SGLang both support speculative decoding.

## Key Concepts

- **Draft model** - small fast model proposes K candidate tokens
- **Target verification** - large model validates candidates in one parallel pass
- **Acceptance/rejection** - matching tokens accepted; mismatch triggers restart
- **Zero quality loss** - output distribution identical to target-only generation
- **2–3× speedup** - typical latency reduction with well-matched draft model
- **Draft selection** - same-family smaller model (e.g., Llama-68M drafts for Llama-70B)
- **vLLM support** - `--speculative-model` flag for draft model configuration
- **Medusa/Eagle** - alternative approaches using target model's own layers as drafters

