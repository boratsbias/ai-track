---
title: Guardrails
layout: default
---

# Guardrails

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Securing RAG](/18-vector-quantization-multimodal-rag/securing-rag/) · **Guardrails**

---

## Overview

Guardrails in RAG systems enforce safety, quality, and policy constraints on both inputs and outputs of the retrieval-generation pipeline. Unlike standalone LLM guardrails, RAG guardrails must also protect against threats embedded in retrieved documents-poisoned knowledge bases, injected instructions in source material, and unauthorized information leakage through retrieval.

A comprehensive RAG guardrail architecture spans four layers: input validation (filtering malicious queries), retrieval filtering (blocking access to unauthorized or harmful documents), generation constraints (preventing the LLM from acting on injected instructions), and output validation (checking responses for toxicity, PII, hallucination, and policy violations).

Guardrail frameworks like NeMo Guardrails, Guardrails AI, and LlamaGuard provide programmable rail definitions that integrate into RAG pipelines. Production deployments combine automated guardrails with human review workflows for high-stakes applications.



## Key Concepts

- **Input guardrails**: Validating and sanitizing user queries before they enter the RAG pipeline
- **Retrieval guardrails**: Filtering retrieved documents for authorization, content policy, and injection threats
- **Output guardrails**: Checking LLM responses for toxicity, PII leakage, hallucination, and policy compliance
- **NeMo Guardrails / Guardrails AI**: Frameworks for defining programmable safety rails in RAG pipelines
- **Content policy enforcement**: Blocking responses that violate organizational usage policies
- **Hallucination detection**: Verifying generated claims against retrieved context before returning to users
- **Defense in depth**: Layering multiple guardrail checks rather than relying on a single validation point
- **Human-in-the-loop escalation**: Routing flagged inputs or outputs to human reviewers for high-stakes decisions


