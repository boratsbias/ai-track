---
title: Hybrid RAG
layout: default
---

# Hybrid RAG

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Hybrid RAG**

---

## Overview

Hybrid RAG combines dense vector retrieval with sparse lexical search (typically BM25 or Elasticsearch) to leverage the strengths of both paradigms. Dense embeddings capture semantic similarity and handle paraphrasing well, while sparse methods excel at exact keyword matches, rare entity names, and domain-specific terminology that embeddings may underweight.

The core insight is that no single retrieval method covers all query types. A user asking "What is the refund policy for order #48291?" needs lexical precision on the order ID, while "How do I return a defective product?" benefits from semantic understanding. Hybrid systems fuse ranked results from both retrievers before passing them to a reranker or directly to the LLM context window.

Implementation typically involves running parallel searches against a vector index and a keyword index, then merging scores using reciprocal rank fusion (RRF), weighted linear combination, or a learned fusion model. Production systems often tune fusion weights per domain and monitor which retriever contributed the winning chunks to guide ongoing optimization.



## Code Example

```python
from langchain.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever

bm25_retriever = BM25Retriever.from_documents(splits)
bm25_retriever.k = 5
vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

ensemble = EnsembleRetriever(
    retrievers=[bm25_retriever, vector_retriever],
    weights=[0.4, 0.6],
)
docs = ensemble.invoke("query here")
```

## Key Concepts

- **Dense retrieval**: Embedding-based similarity search using bi-encoders for semantic matching
- **Sparse retrieval**: BM25, TF-IDF, or inverted-index search for keyword and exact-match recall
- **Reciprocal Rank Fusion (RRF)**: Score-agnostic method merging ranked lists by summing 1/(k + rank)
- **Weighted fusion**: Linear combination of normalized dense and sparse scores with tunable alpha
- **Query-adaptive weighting**: Dynamically shifting dense vs. sparse emphasis based on query type
- **Two-stage retrieval**: Hybrid first-stage recall followed by cross-encoder reranking for precision
- **Index synchronization**: Keeping vector and keyword indexes aligned on document updates
- **Latency trade-offs**: Parallel retrieval reduces wall-clock time but doubles infrastructure cost

## Interview Questions

**Q: Why combine dense and sparse retrieval instead of using one alone?**
A: No single retriever covers all query types. Dense embeddings handle paraphrases and semantic similarity well, while BM25 excels at exact keyword matches, rare entity names, and domain-specific terminology. A query like "refund policy for order #48291" needs lexical precision on the order ID, while "how to return a defective product" benefits from semantic understanding—hybrid search handles both.

**Q: What is reciprocal rank fusion and why is it popular for hybrid search?**
A: RRF merges ranked lists from multiple retrievers by summing 1/(k + rank) for each document across all lists, with k typically set to 60. It is score-agnostic, so you do not need to normalize incompatible scoring scales between BM25 and cosine similarity. Documents that rank highly in both retrievers naturally rise to the top of the fused list.

**Q: How do you tune the balance between dense and sparse retrieval?**
A: Start with equal weighting or pure RRF, then evaluate on a domain-specific query set and adjust fusion weights based on which retriever contributed winning results. Some systems use query-adaptive weighting—boosting sparse retrieval for queries with rare terms or IDs and dense retrieval for conceptual questions. Monitor retrieval logs in production to guide ongoing tuning.

**Q: What infrastructure challenges come with hybrid RAG?**
A: You must maintain both a vector index and a keyword index, keeping them synchronized as documents are added or updated. Parallel retrieval reduces latency but doubles search infrastructure cost. You also need a fusion layer and often a reranker downstream, which adds complexity to the pipeline compared to vanilla dense-only RAG.

