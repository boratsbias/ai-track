---
title: BM25
layout: default
---

# BM25

[Home](/) · [Module 16](/16-foundations-of-rag/) · [Foundations of RAG](/16-foundations-of-rag/foundations-of-rag/) · **BM25**

---

## Overview

BM25 (Best Matching 25) is a probabilistic lexical ranking function that scores documents based on term frequency and inverse document frequency. Despite predating neural embedding models by decades, BM25 remains a strong baseline for text retrieval and a critical component of hybrid RAG systems.

BM25 scores documents by summing term weights: for each query term, compute TF (term frequency in document, with saturation) multiplied by IDF (inverse document frequency across the corpus). Document length normalization prevents long documents from dominating scores purely due to containing more words. The algorithm requires no training data-just an inverted index of term-document frequencies.

BM25 excels at exact keyword matching: product names, error codes, technical terms, and proper nouns that dense embeddings may miss due to semantic generalization. It fails on semantic queries where different words express the same meaning ("automobile" vs. "car"). This complementarity with dense retrieval makes BM25 essential in hybrid search pipelines.

In RAG, BM25 is typically combined with dense vector search via reciprocal rank fusion (RRF) or weighted score combination. Elasticsearch, OpenSearch, and dedicated libraries (rank_bm25) provide production-ready BM25 implementations. Many vector databases now support hybrid search natively.

## Code Example

```python
from rank_bm25 import BM25Okapi

corpus = [doc.page_content.split() for doc in chunks]
bm25 = BM25Okapi(corpus)
query_tokens = "transformer attention".split()
scores = bm25.get_scores(query_tokens)
top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:5]
```

## Key Concepts

- **Term frequency (TF)**: How often a query term appears in a document; with saturation to prevent over-weighting
- **Inverse document frequency (IDF)**: Rare terms across the corpus score higher than common terms
- **Document length normalization**: Penalizes long documents to prevent length-based score inflation
- **Inverted index**: Data structure mapping terms to documents; enables fast BM25 scoring without scanning all docs
- **Exact match strength**: BM25 reliably finds documents containing specific terms, codes, and names
- **Semantic weakness**: Cannot match paraphrases or synonyms not sharing literal terms
- **Hybrid with dense**: Combine BM25 and vector search via RRF for best of lexical + semantic retrieval
- **rank_bm25 library**: Python implementation; Elasticsearch/OpenSearch for production-scale BM25 indexes

## Interview Questions

**Q: What is BM25 and why is it still relevant in the age of neural embeddings?**
A: BM25 is a probabilistic lexical ranking function that scores documents based on term frequency with saturation and inverse document frequency. It requires no training data—just an inverted index—and excels at exact keyword matching for product names, error codes, and technical terms. Dense embeddings can miss these exact matches due to semantic generalization, which is why BM25 remains essential in hybrid pipelines.

**Q: How does BM25 handle document length normalization?**
A: BM25 penalizes long documents so they do not dominate scores simply by containing more words. Term frequency is also saturated, meaning repeated occurrences of a term contribute diminishing returns beyond a point. Together, these mechanisms prevent a 10-page document from outranking a focused paragraph just because it mentions a query term more times.

**Q: What are BM25's main weaknesses compared to dense retrieval?**
A: BM25 cannot match paraphrases or synonyms that do not share literal terms—"automobile" will not match "car." It also struggles with semantic queries where the user's phrasing differs entirely from the document's vocabulary. This complementarity is exactly why production RAG systems combine BM25 with dense vector search rather than choosing one alone.

**Q: How do you combine BM25 with dense retrieval in practice?**
A: The most common approach is reciprocal rank fusion, which merges ranked lists from both retrievers without needing score normalization. Alternatively, you can use weighted linear combination of normalized scores with a tunable alpha. Run both searches in parallel, fuse the results, and optionally pass the merged set to a reranker for final ordering.

