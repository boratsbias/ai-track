---
title: Embedding Models
layout: default
---

# Embedding Models

[Home](/) · [Module 16](/16-foundations-of-rag/) · [Foundations of RAG](/16-foundations-of-rag/foundations-of-rag/) · **Embedding Models**

---

## Overview

Embedding models are the retrieval engine of RAG systems, determining which documents are found for a given query. The choice of embedding model directly impacts retrieval recall, latency, and cost. A bi-encoder embeds queries and documents independently into dense vectors, enabling efficient pre-computation of document vectors and fast similarity search at query time.

Modern embedding models are trained with contrastive objectives on large-scale query-document pairs (MS MARCO, NLI datasets, synthetic pairs). Models like E5, BGE, GTE, and Nomic produce 768–1024 dimensional vectors where cosine similarity approximates semantic relevance. Asymmetric models use different encoding for queries vs. documents (query/passage prefixes) to optimize retrieval accuracy.

For RAG, key model selection criteria include domain match (general vs. specialized models for code, legal, medical), language support (monolingual vs. multilingual), embedding dimension (affecting storage and search speed), and benchmark performance on retrieval tasks (MTEB retrieval scores). Fine-tuning on domain-specific query-document pairs can significantly improve recall on specialized corpora.

Embedding quality is the ceiling for RAG accuracy-no amount of prompt engineering or generation model improvement compensates for retrieving the wrong documents. Benchmark embedding models on your specific query set before committing to a production choice.

## Key Concepts

- **Bi-encoder architecture**: Query and document encoded independently; similarity computed post-hoc
- **Contrastive training**: InfoNCE loss on (query, relevant doc, irrelevant docs) triplets
- **Asymmetric encoding**: Different prefixes for queries ("query:") and documents ("passage:") improve retrieval
- **Model selection criteria**: Domain fit, language, dimension, MTEB retrieval score, inference latency
- **Popular models**: E5 (Microsoft), BGE (BAAI), GTE (Alibaba), Nomic Embed, text-embedding-3 (OpenAI)
- **Recall@k**: Primary metric-fraction of queries where a relevant document appears in top-k results
- **Re-embedding cost**: Changing models requires re-embedding entire corpus; choose carefully
- **Fine-tuning for domain**: Even 1K–10K domain pairs can significantly improve retrieval on specialized data

