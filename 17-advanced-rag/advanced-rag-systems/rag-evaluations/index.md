---
title: RAG Evaluations
layout: default
---

# RAG Evaluations

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **RAG Evaluations**

---

## Overview

RAG evaluation measures how well a retrieval-augmented system finds relevant context and generates faithful, accurate answers. Unlike standalone LLM evaluation, RAG evaluation must assess both the retrieval pipeline (did we find the right documents?) and the generation pipeline (did the LLM use them correctly?). Poor retrieval cannot be compensated by a better prompt, making retrieval metrics a first-class concern.

Evaluation frameworks like RAGAS, DeepEval, and TruLens provide automated metrics including context precision, context recall, faithfulness (groundedness), and answer relevance. Context precision measures whether retrieved chunks are actually useful; context recall checks if all necessary information was retrieved; faithfulness verifies the answer is supported by the retrieved context rather than hallucinated.

Production RAG evaluation combines automated metrics with human review on curated golden datasets. Golden sets contain question-answer pairs with known relevant document IDs, enabling reproducible benchmarking across embedding models, chunking strategies, and retrieval configurations. Continuous evaluation in CI/CD catches regressions when indexes, models, or prompts change.



## Key Concepts

- **Context precision**: Fraction of retrieved chunks that are relevant to answering the query
- **Context recall**: Whether all information needed for the ground-truth answer appears in retrieved context
- **Faithfulness / groundedness**: Degree to which the generated answer is supported by retrieved documents
- **Answer relevance**: How well the final response addresses the user's original question
- **Golden dataset**: Curated queries with known relevant documents and reference answers
- **RAGAS framework**: Open-source library providing reference-free and reference-based RAG metrics
- **Retrieval-only vs. end-to-end eval**: Separating retrieval quality from generation quality
- **Regression testing**: Running evaluation suites in CI when changing embeddings or chunk sizes
- **LLM-as-judge**: Using a strong LLM to score faithfulness and relevance at scale


