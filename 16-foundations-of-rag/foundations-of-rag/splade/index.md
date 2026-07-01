---
title: SPLADE
layout: default
---

# SPLADE

[Home](/) · [Module 16](/16-foundations-of-rag/) · [Foundations of RAG](/16-foundations-of-rag/foundations-of-rag/) · **SPLADE**

---

## Overview

SPLADE (Sparse Lexical and Expansion Model) bridges the gap between traditional lexical retrieval (BM25) and dense semantic search by learning sparse, high-dimensional representations that combine the efficiency of inverted indexes with the expressiveness of neural models. SPLADE produces sparse vectors where each dimension corresponds to a vocabulary term with a learned weight.

Unlike BM25's hand-crafted TF-IDF weighting, SPLADE uses a BERT-based encoder with two key mechanisms: log-saturation activation (ensuring non-negative, sparse term weights) and FLOPS regularization (controlling the average number of active dimensions per document). The result is a learned sparse representation that expands queries and documents to related terms-"machine learning" might also activate "deep learning" and "neural networks."

SPLADE vectors are stored in inverted indexes just like BM25, enabling equally fast retrieval. The key advantage over BM25 is learned term expansion and contextual weighting: SPLADE understands that "Python" in a programming context should activate differently than "Python" in a biology context. Over SPLADE v1, v2, and v3, performance has steadily improved while maintaining sparsity.

In RAG pipelines, SPLADE serves as the sparse component in hybrid retrieval, paired with dense embeddings for semantic matching. Elasticsearch and other search engines now support SPLADE-style sparse vectors natively.

## Key Concepts

- **Learned sparse representations**: Neural model produces sparse vectors indexed by vocabulary terms
- **Log-saturation activation**: log(1 + ReLU(logits)) ensures non-negative, sparse, interpretable weights
- **FLOPS regularization**: Training penalty controlling average sparsity (number of active terms per document)
- **Term expansion**: Activates related terms not literally present-learned synonymy and co-occurrence
- **Inverted index compatible**: Sparse vectors stored and searched via standard inverted index structures
- **Contextual weighting**: Same term weighted differently based on surrounding context (polysemy handling)
- **SPLADE variants**: v1 (base), v2 (distilled, faster), v3 (improved expansion and efficiency)
- **Hybrid retrieval role**: Sparse component complementing dense embeddings in production RAG pipelines

