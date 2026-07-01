---
title: SGLang
layout: default
---

# SGLang

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **SGLang**

---

## Overview

SGLang is a fast serving framework for LLMs and vision-language models with RadixAttention for prefix caching and a flexible frontend language for complex generation workflows. It matches or exceeds vLLM throughput while offering superior support for agentic and structured output patterns.

RadixAttention caches KV states for shared prompt prefixes in a radix tree, dramatically accelerating multi-turn conversations and RAG workloads where system prompts and retrieved documents repeat across requests.

SGLang's frontend language enables programmatic control over generation (forking, constraints, multi-step pipelines) essential for agent and tool-use workflows.

## Key Concepts

- **RadixAttention** - radix tree KV cache for shared prefix reuse across requests
- **Prefix caching** - RAG and multi-turn workloads benefit from cached system prompts
- **Frontend language** - Python DSL for complex generation control flows
- **Structured output** - JSON schema, regex constraints during generation
- **Throughput** - competitive with vLLM; often faster on prefix-heavy workloads
- **Multi-modal** - supports vision-language models alongside text-only LLMs
- **OpenAI API** - compatible server with /v1/chat/completions endpoint
- **Agent workflows** - fork, join, and conditional generation for tool-use agents

