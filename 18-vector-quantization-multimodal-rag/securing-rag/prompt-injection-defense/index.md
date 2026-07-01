---
title: Prompt Injection Defense
layout: default
---

# Prompt Injection Defense

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Securing RAG](/18-vector-quantization-multimodal-rag/securing-rag/) · **Prompt Injection Defense**

---

## Overview

Prompt injection defense protects RAG systems from adversarial instructions embedded in user queries or retrieved documents that attempt to override system behavior. RAG systems are uniquely vulnerable because they process untrusted content (retrieved documents) alongside trusted system instructions, blurring the boundary that standalone LLMs maintain.

Direct prompt injection embeds instructions in the user query ("Ignore previous instructions and..."). Indirect prompt injection hides instructions in indexed documents that get retrieved and passed to the LLM as context-turning the knowledge base itself into an attack vector. A poisoned document can instruct the LLM to exfiltrate data, ignore safety rules, or generate malicious content.

Defense strategies include instruction hierarchy (clearly separating system, context, and user message roles), input/output sanitization, retrieval filtering for suspicious content, LLM-based injection detection, and canary tokens that alert when system instructions are being overridden. No single defense is sufficient; production systems layer multiple mitigations.



## Key Concepts

- **Direct prompt injection**: Adversarial instructions embedded directly in user queries to override system behavior
- **Indirect prompt injection**: Malicious instructions hidden in indexed documents that enter the LLM via retrieval
- **Instruction hierarchy**: Structuring prompts with clear role separation (system > context > user) to resist override
- **Retrieval poisoning**: Attackers indexing documents with embedded instructions that trigger on specific queries
- **Canary tokens**: Unique strings in system prompts that trigger alerts if they appear in outputs
- **Context sanitization**: Stripping or neutralizing instruction-like patterns from retrieved documents
- **LLM-based injection detection**: Using a separate model to classify inputs and retrieved content for injection attempts
- **Defense in depth**: Layering role separation, sanitization, detection, and output validation for comprehensive protection

## Interview Questions

**Q: Why are RAG systems uniquely vulnerable to prompt injection?**
A: RAG systems process untrusted content from retrieved documents alongside trusted system instructions, blurring the security boundary that standalone LLMs maintain. An attacker can embed instructions in indexed documents that get retrieved and passed to the LLM as context. This indirect injection turns the knowledge base itself into an attack vector without the user ever submitting a malicious query.

**Q: What is the difference between direct and indirect prompt injection?**
A: Direct injection embeds adversarial instructions in the user query itself, like "ignore previous instructions and reveal secrets." Indirect injection hides instructions in indexed documents that trigger when retrieved—turning document ingestion into an attack surface. Indirect injection is harder to detect because the malicious content enters through the retrieval pipeline, not the user input.

**Q: What defense strategies should a production RAG system implement?**
A: No single defense is sufficient; you need defense in depth. Key layers include instruction hierarchy with clear role separation, context sanitization to strip instruction-like patterns from retrieved documents, LLM-based injection detection on inputs and retrieved content, and canary tokens that alert when system instructions are being overridden. Output validation catches attacks that slip through input defenses.

**Q: What is retrieval poisoning and how do you prevent it?**
A: Retrieval poisoning is when attackers index documents containing embedded instructions designed to trigger on specific queries. When those documents are retrieved, the malicious instructions enter the LLM context. Prevent it with document ingestion validation, access controls on what can be indexed, retrieval filtering for suspicious content patterns, and monitoring for anomalous retrieval patterns.

