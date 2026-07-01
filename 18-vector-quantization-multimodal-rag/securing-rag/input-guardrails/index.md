---
title: Input Guardrails
layout: default
---

# Input Guardrails

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Securing RAG](/18-vector-quantization-multimodal-rag/securing-rag/) · **Input Guardrails**

---

## Overview

Input guardrails validate and sanitize user queries before they enter the RAG pipeline, preventing malicious inputs from manipulating retrieval or generation behavior. In RAG systems, the attack surface includes not just direct prompt injection in user queries but also indirect injection through retrieved documents that the LLM processes as trusted context.

Input guardrails screen for prompt injection attempts (instructions embedded in queries designed to override system behavior), jailbreak patterns, off-topic requests, and queries that attempt to exfiltrate system prompts or retrieve unauthorized documents. They also enforce rate limits, query length bounds, and content policy filters.

Effective input guardrails use a combination of rule-based pattern matching, ML classifiers trained on adversarial examples, and LLM-based intent classification. They must balance security with usability-overly aggressive filtering blocks legitimate queries and degrades user experience.



## Key Concepts

- **Prompt injection detection**: Identifying queries containing instructions designed to override system behavior
- **Jailbreak pattern matching**: Detecting known jailbreak templates and adversarial query structures
- **Intent classification**: ML models categorizing query intent to block off-topic or malicious requests
- **Query sanitization**: Stripping HTML, special characters, and encoded payloads before processing
- **Rate limiting**: Preventing abuse through query frequency caps per user or session
- **Authorization checks**: Verifying the user has permission to query the requested knowledge domain
- **Indirect injection awareness**: Recognizing that retrieved content can contain injected instructions
- **False positive management**: Tuning guardrail sensitivity to avoid blocking legitimate user queries


