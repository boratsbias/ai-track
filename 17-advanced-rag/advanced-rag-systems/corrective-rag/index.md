---
title: Corrective RAG
layout: default
---

# Corrective RAG

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Corrective RAG**

---

## Overview

Corrective RAG (CRAG) adds a retrieval evaluator that assesses the quality of retrieved documents and triggers corrective actions when retrieval fails. Standard RAG blindly passes whatever the retriever returns into the LLM context, even when results are irrelevant or incomplete. CRAG detects this failure mode and responds with fallback strategies.

The CRAG pipeline works in three stages: retrieve documents, evaluate their relevance using a lightweight classifier or LLM judge, then route based on the evaluation score. High-confidence relevant results proceed to generation as normal. Low-confidence results trigger web search or query rewriting as a corrective fallback. Completely irrelevant results cause the system to abstain from using retrieved context.

This corrective loop dramatically reduces hallucinations caused by irrelevant context-a common failure mode where the LLM fabricates answers to fit noisy retrieved passages. CRAG is especially valuable when the knowledge base has coverage gaps or when queries fall outside the indexed domain.



## Key Concepts

- **Retrieval evaluator**: Classifier or LLM judge scoring retrieved document relevance before generation
- **Corrective fallback**: Web search, query rewriting, or alternative index lookup when quality is low
- **Three-way routing**: Correct (proceed), ambiguous (correct and retry), incorrect (abstain or fallback)
- **Knowledge stripper**: Extracting only verified relevant sentences from retrieved documents
- **Web search augmentation**: Falling back to real-time web retrieval when local KB lacks coverage
- **Confidence thresholds**: Tunable cutoffs determining when to trust retrieval vs. trigger correction
- **Hallucination reduction**: Preventing the LLM from grounding answers in irrelevant retrieved noise
- **Decompose-then-verify**: Breaking retrieved content into atomic claims and verifying each

## Interview Questions

**Q: What failure mode does Corrective RAG address?**
A: Standard RAG blindly passes whatever the retriever returns into the LLM context, even when results are irrelevant or incomplete. This causes hallucinations where the model fabricates answers to fit noisy retrieved passages. CRAG adds a retrieval evaluator that scores document relevance and triggers corrective actions when quality is low.

**Q: Walk me through the three-way routing in CRAG.**
A: After retrieval, a lightweight classifier or LLM judge scores each document's relevance. High-confidence relevant results proceed to generation as normal. Ambiguous results trigger corrective actions like web search or query rewriting. Completely irrelevant results cause the system to abstain from using retrieved context or fall back to alternative sources.

**Q: What corrective fallback strategies does CRAG use?**
A: When local retrieval quality is low, CRAG can trigger web search for real-time information, rewrite the query and retry retrieval, or look up alternative indexes. A knowledge stripper may also extract only verified relevant sentences from noisy retrieved documents before passing them to the LLM. The specific fallback depends on configured confidence thresholds.

**Q: When is CRAG especially valuable?**
A: CRAG helps most when your knowledge base has coverage gaps, when queries frequently fall outside the indexed domain, or when retrieval quality is inconsistent. It is particularly important in domains where grounding answers in irrelevant context is worse than admitting uncertainty. The evaluator adds latency but dramatically reduces hallucination from noisy retrieval.

