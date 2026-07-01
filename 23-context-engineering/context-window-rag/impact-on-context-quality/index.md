---
title: Impact on Context Quality
layout: default
---

# Impact on Context Quality

[Home](/) · [Module 23](/23-context-engineering/) · [Context Window Anatomy & RAG as Context Construction](/23-context-engineering/context-window-rag/) · **Impact on Context Quality**

---

## Overview

What you put in the context window directly determines output quality. Irrelevant retrieved chunks add noise; stale conversation history confuses the model; oversized tool results crowd out instructions. Context quality often matters more than model choice.

Key quality factors: relevance (does each chunk help answer the question?), recency (is information current?), position (critical info at beginning or end), and diversity (multiple perspectives vs. redundant chunks). Reranking and filtering improve relevance.

Measure context quality with ablation tests: remove retrieval, truncate history, or strip tool results and observe output changes. If quality doesn't change when you remove context, that context was noise.

## Key Concepts

- Irrelevant context adds noise and degrades output
- Relevance, recency, position, and diversity as quality factors
- "Lost in the middle"-place critical info at start/end
- Reranking and filtering improve chunk relevance
- Stale history and verbose tool results waste window space
- Ablation testing: remove context, measure quality change
- Context quality often matters more than model choice

