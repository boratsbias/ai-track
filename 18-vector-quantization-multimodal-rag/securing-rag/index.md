---
title: Securing RAG
layout: default
---

# Securing RAG

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Securing RAG](/18-vector-quantization-multimodal-rag/securing-rag/)

---

## Overview

RAG systems introduce unique attack surfaces: adversarial documents in the knowledge base, prompt injection via retrieved context, and PII leakage through generated responses. Security must be designed into the RAG pipeline, not bolted on.

RAG security failures can expose private data or allow attackers to manipulate model behavior through the retrieval channel.

## Key Concepts

- Implement PII detection and masking in documents and generated responses
- Deploy input guardrails to filter malicious queries and injection attempts
- Apply output guardrails to prevent harmful, off-topic, or data-leaking responses
- Defend against prompt injection attacks delivered through retrieved documents
- Design guardrail architectures: rule-based, classifier-based, and LLM-based
- Audit RAG pipelines for data leakage paths from knowledge base to user output
- Test RAG security with adversarial document injection and red-team scenarios

## Topics

- [PII Masking](./pii-masking/)
- [Guardrails](./guardrails/)
- [Input Guardrails](./input-guardrails/)
- [Output Guardrails](./output-guardrails/)
- [Prompt Injection Defense](./prompt-injection-defense/)
