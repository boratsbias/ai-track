---
title: Deduplication and filtering pipelines
layout: default
---

# Deduplication and filtering pipelines

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **Deduplication and filtering pipelines**

---

## Overview

Raw training corpora-especially web scrapes and synthetic outputs-contain near-duplicates, low-quality examples, and toxic or PII-laden content. Deduplication and filtering pipelines remove redundant and harmful data before fine-tuning, improving data efficiency and model safety.

Exact deduplication catches identical strings; fuzzy deduplication uses MinHash, SimHash, or embedding similarity to find near-duplicates that waste training compute without adding information. Filtering applies heuristic and model-based quality scores to retain high-value examples.

These pipelines are especially critical for synthetic datasets where LLM generators produce repetitive patterns. A well-designed pipeline typically runs dedup first, then quality filtering, then format validation.

## Key Concepts

- **Exact dedup** - hash-based removal of identical records
- **MinHash/LSH** - approximate near-duplicate detection at scale
- **SimHash** - fingerprint-based similarity for document-level dedup
- **Embedding dedup** - cosine similarity threshold on sentence/document embeddings
- **Quality heuristics** - min/max length, language detection, perplexity filters
- **LLM-as-judge filtering** - score examples and discard below threshold
- **PII redaction** - detect and remove emails, phone numbers, SSNs
- **Pipeline ordering** - dedup → quality filter → format validation → train split

