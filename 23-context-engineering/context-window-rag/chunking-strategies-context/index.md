---
title: Chunking Strategies
layout: default
---

# Chunking Strategies

[Home](/) · [Module 23](/23-context-engineering/) · [Context Window Anatomy & RAG as Context Construction](/23-context-engineering/context-window-rag/) · **Chunking Strategies**

---

## Overview

Chunking splits documents into pieces small enough to embed, retrieve, and fit in the context window. Chunk size, overlap, and boundary strategy directly impact retrieval precision and the completeness of information available to the model.

Common strategies: fixed-size (512 tokens with 50 overlap), semantic (split on paragraph/section boundaries), recursive (hierarchical splitting by headers then paragraphs), and document-structure-aware (respect tables, code blocks, lists as atomic units).

Too-small chunks lose context; too-large chunks dilute relevance signals in embedding space and waste context window space. Tune chunk size against your embedding model, document types, and typical query granularity.

## Key Concepts

- Fixed-size: token count with overlap between chunks
- Semantic: split on paragraph, section, or topic boundaries
- Recursive: hierarchical splitting (headers → paragraphs)
- Structure-aware: preserve tables, code, lists as units
- Too-small chunks lose surrounding context
- Too-large chunks dilute embedding relevance signals
- Tune against embedding model and document types

