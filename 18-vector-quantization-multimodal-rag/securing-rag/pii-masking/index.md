---
title: PII Masking
layout: default
---

# PII Masking

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Securing RAG](/18-vector-quantization-multimodal-rag/securing-rag/) · **PII Masking**

---

## Overview

PII masking in RAG pipelines detects and redacts personally identifiable information before it enters the retrieval index or appears in LLM-generated responses. RAG systems ingest documents that may contain names, email addresses, phone numbers, social security numbers, and other sensitive data-embedding this PII into vector indexes creates persistent exposure risks.

Masking operates at two points: during ingestion (preventing PII from being indexed) and during generation (preventing the LLM from surfacing PII in responses). Detection uses NER models, regex patterns, and specialized PII classifiers to identify sensitive entities. Redaction replaces detected PII with tokens like [NAME], [EMAIL], or irreversible hashes.

Production RAG systems must comply with GDPR, HIPAA, and other privacy regulations. PII masking is often combined with access controls (users only retrieve documents they're authorized to see) and audit logging to create a defense-in-depth privacy architecture.



## Key Concepts

- **Ingestion-time masking**: Detecting and redacting PII before documents are chunked and indexed
- **Generation-time filtering**: Scanning LLM outputs for PII before returning responses to users
- **NER-based detection**: Named entity recognition models identifying person names, locations, and organizations
- **Regex pattern matching**: Rule-based detection for structured PII (SSN, credit cards, phone numbers)
- **Token replacement**: Substituting detected PII with placeholder tokens or irreversible hashes
- **Reversible vs. irreversible masking**: Tokenization allowing authorized de-masking vs. permanent redaction
- **GDPR/HIPAA compliance**: Regulatory requirements driving PII handling in enterprise RAG deployments
- **Masking impact on retrieval**: Ensuring redaction doesn't destroy semantic meaning needed for accurate retrieval


