---
title: Rerankers
layout: default
---

# Rerankers

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Rerankers**

---

## Overview

Rerankers are second-stage models that rescore a candidate set of retrieved documents for relevance to the query. First-stage retrievers (bi-encoders, BM25) prioritize speed and recall, often returning 20–100 candidates. Rerankers apply a more expensive but precise relevance model to reorder this shortlist before feeding the top-k results to the LLM.

Cross-encoder rerankers jointly encode the query and each document passage, enabling full cross-attention between query tokens and document tokens. This produces much more accurate relevance scores than bi-encoders (which encode query and document independently) but is too slow for full-corpus search. The two-stage retrieve-then-rerank pattern is the standard production architecture for high-quality RAG.

Popular reranker models include Cohere Rerank, BGE-Reranker, and ms-marco fine-tuned cross-encoders. Reranking can improve precision@5 by 10–30% over first-stage retrieval alone. The key tuning parameters are the first-stage recall (how many candidates to pass) and the final k sent to the LLM context window.



## Code Example

```python
from sentence_transformers import CrossEncoder

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
pairs = [[query, doc.page_content] for doc in retrieved_docs]
scores = reranker.predict(pairs)
reranked = [doc for _, doc in sorted(zip(scores, retrieved_docs), reverse=True)]
```

## Key Concepts

- **Cross-encoder reranking**: Joint query-document encoding with full cross-attention for precise scoring
- **Bi-encoder vs. cross-encoder**: Bi-encoders are fast but less accurate; cross-encoders are accurate but slow at scale
- **Two-stage retrieval**: Fast first-stage recall (top-50 to top-100) followed by reranker precision (top-5 to top-10)
- **Cohere Rerank / BGE-Reranker**: Production-grade reranker APIs and open-source models
- **Latency budget**: Reranking N documents takes O(N) cross-encoder forward passes
- **Score thresholding**: Discarding candidates below a relevance threshold before LLM context
- **Reranker-only retrieval**: Using rerankers on a pre-filtered set for small corpora (<10K documents)
- **Listwise vs. pointwise reranking**: Scoring documents independently vs. comparing them as a set

## Interview Questions

**Q: Why do production RAG systems use a two-stage retrieve-then-rerank architecture?**
A: First-stage retrievers like bi-encoders and BM25 prioritize speed and recall, returning 20–100 candidates quickly. Rerankers apply a more expensive but precise relevance model to reorder this shortlist before feeding the top results to the LLM. This pattern is standard because cross-encoders are too slow for full-corpus search but dramatically improve precision on a small candidate set.

**Q: What is the difference between a bi-encoder and a cross-encoder reranker?**
A: A bi-encoder encodes the query and document independently into separate vectors, enabling fast pre-computed index search but limiting interaction between query and document tokens. A cross-encoder jointly processes the query-document pair with full cross-attention, producing much more accurate relevance scores. The trade-off is that cross-encoders require a forward pass per query-document pair at inference time.

**Q: How do you choose how many candidates to pass to the reranker?**
A: You want enough candidates to ensure relevant documents are in the pool—typically top 50 to 100 from first-stage retrieval—without making reranking latency prohibitive. Then send only the top 5 to 10 reranked results to the LLM context window. Tune both numbers empirically: too few candidates risks missing relevant docs, too many wastes reranker compute.

**Q: When might you skip reranking in a RAG pipeline?**
A: For small corpora under 10,000 documents, you might use a cross-encoder directly on the full set since latency is manageable. Reranking also adds less value when first-stage retrieval is already highly accurate or when latency budgets are extremely tight. In most production systems with large indexes, though, the precision gain of 10–30% at top-k justifies the added stage.

