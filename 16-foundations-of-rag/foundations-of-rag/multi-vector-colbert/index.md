---
title: Multi Vector COLBERT
layout: default
---

# Multi Vector COLBERT

[Home](/) · [Module 16](/16-foundations-of-rag/) · [Foundations of RAG](/16-foundations-of-rag/foundations-of-rag/) · **Multi Vector COLBERT**

---

## Overview

ColBERT (Contextualized Late Interaction over BERT) represents a paradigm shift in retrieval: instead of compressing a document into a single vector, ColBERT produces one embedding per token, enabling fine-grained token-level matching between queries and documents at search time.

The ColBERT architecture uses a BERT encoder to produce contextualized token embeddings for both queries and documents. Retrieval scoring uses MaxSim: for each query token, find the maximum similarity to any document token, then sum these max similarities across all query tokens. This late interaction captures partial matches-a query about "neural network training" strongly matches a document discussing "deep learning optimization" through individual token alignments.

ColBERTv2 introduced residual compression to make multi-vector retrieval practical at scale. Instead of storing full token vectors, documents are represented as centroids plus small residual offsets, reducing storage roughly 10x while preserving retrieval quality. Optimized indexes (PLAID, RAGatouille) enable sub-linear search over compressed multi-vector representations.

In RAG, ColBERT serves as a high-accuracy retriever or reranker. A common pattern uses dense bi-encoder retrieval for first-pass candidate generation (fast, broad), then ColBERT MaxSim scoring to rerank the top candidates (accurate, fine-grained). This two-stage approach balances latency and retrieval quality.

## Code Example

```python
from ragatouille import RAGPretrainedModel

RAG = RAGPretrainedModel.from_pretrained("colbert-ir/colbertv2.0")
RAG.index(index_name="my_corpus", collection=[c.page_content for c in chunks])
results = RAG.search(query="How does late interaction work?", k=3)
```

## Key Concepts

- **Late interaction**: Query and document encoded separately; token-level matching at search time only
- **MaxSim scoring**: score(q,d) = Σᵢ max_j(cos(qᵢ, d_j)); sum of best token matches per query token
- **Token-level embeddings**: Each token gets its own vector; no pooling into single document representation
- **ColBERTv2 compression**: Residual vector compression reduces storage ~10x vs. full token vectors
- **Partial matching**: "ML training" matches "deep learning optimization" via individual token similarities
- **PLAID indexing**: Cluster-based index partitioning for efficient multi-vector search at scale
- **Two-stage RAG**: Dense bi-encoder for candidate generation → ColBERT reranking for precision
- **Storage cost**: N tokens per document × vector dimension; compression and two-stage pipelines mitigate cost

## Interview Questions

**Q: How does ColBERT differ from standard bi-encoder dense retrieval?**
A: A bi-encoder compresses an entire document into a single vector, losing token-level detail. ColBERT produces one embedding per token and scores documents using MaxSim—finding the best-matching document token for each query token and summing those similarities. This late interaction captures partial matches that single-vector approaches miss, like "ML training" aligning with "deep learning optimization."

**Q: What is MaxSim scoring and why is it effective?**
A: MaxSim computes, for each query token, the maximum cosine similarity to any document token, then sums across all query tokens. It rewards documents that have strong token-level alignments even when overall semantic similarity is moderate. This fine-grained matching is why ColBERT often outperforms bi-encoders on retrieval benchmarks.

**Q: Why is ColBERT storage expensive, and how is ColBERTv2 addressing it?**
A: Storing one vector per token per document scales poorly—a 200-token passage at 768 dimensions is far larger than a single dense embedding. ColBERTv2 uses residual compression, representing documents as centroids plus small residual offsets, reducing storage roughly 10x. Combined with indexes like PLAID, this makes multi-vector retrieval practical at production scale.

**Q: How would you use ColBERT in a production RAG pipeline?**
A: The standard pattern is two-stage retrieval: use a fast bi-encoder or BM25 for first-pass candidate generation over the full corpus, then apply ColBERT MaxSim reranking on the top 50–100 candidates. This balances the latency of full-corpus multi-vector search against ColBERT's superior precision on a shortlist.

