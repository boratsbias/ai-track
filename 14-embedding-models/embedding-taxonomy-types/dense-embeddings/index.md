---
title: Dense Embeddings
layout: default
---

# Dense Embeddings

[Home](/) · [Module 14](/14-embedding-models/) · [Embedding Taxonomy & Types](/14-embedding-models/embedding-taxonomy-types/) · **Dense Embeddings**

---

## Overview

Dense embeddings are the most widely used representation for semantic search and retrieval-augmented generation (RAG). A dense embedding model encodes an entire text passage into a single fixed-length vector-typically 384, 768, or 1024 dimensions-where nearby vectors in cosine or dot-product space indicate semantically similar content.

Models like sentence-transformers (MPNet, E5, BGE, GTE) are trained with contrastive objectives: pull semantically related text pairs closer in embedding space while pushing unrelated pairs apart. The result is a vector space where "How do I reset my password?" and "Forgotten login credentials recovery" map to nearby points despite sharing few words.

Dense embeddings excel at semantic matching-synonyms, paraphrases, and conceptual similarity-but can miss exact keyword matches that sparse methods capture. They require approximate nearest neighbor indexes (HNSW, IVF) for scalable search over millions of vectors. Storage grows linearly with corpus size and embedding dimension.

Dense embeddings serve as the baseline against which sparse, binary, quantized, and multi-vector alternatives are compared. Most RAG systems start with a strong dense retriever before adding hybrid or reranking layers.

## Code Example

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")
embeddings = model.encode(
    ["What is RAG?", "Retrieval augmented generation combines search with LLMs"],
    normalize_embeddings=True,
)
similarity = embeddings[0] @ embeddings[1].T  # cosine sim if normalized
```

## Key Concepts

- **Fixed-dimension vectors**: Every input produces a vector of the same length regardless of text length
- **Pooling strategies**: Mean pooling, CLS token, or last-token pooling aggregates token-level hidden states into one vector
- **Contrastive training**: InfoNCE or triplet loss trains embeddings using positive pairs (query-relevant doc) and hard negatives
- **L2 normalization**: Unit-length vectors make dot product equivalent to cosine similarity
- **Sentence-transformers**: Framework wrapping transformer encoders with pooling and contrastive fine-tuning for embedding tasks
- **MTEB benchmark**: Massive Text Embedding Benchmark evaluates models across classification, clustering, retrieval, and STS tasks
- **Asymmetric retrieval**: Query and document encoders may differ (e.g., E5's "query:" / "passage:" prefixes) for improved search
- **ANN indexes**: HNSW and IVF-PQ enable sub-linear search over millions of dense vectors

## Interview Questions

**Q: What is a dense embedding and how does it differ from sparse retrieval?**
A: A dense embedding maps an entire text passage into a single fixed-length vector, typically 384–1024 dimensions, where semantic similarity is measured by cosine or dot product. Unlike sparse methods like BM25 that match on exact terms, dense embeddings capture meaning across paraphrases and synonyms. The trade-off is that dense models can miss rare keywords or exact identifiers that lexical search handles well.

**Q: How are dense embedding models typically trained?**
A: Most production embedding models use contrastive learning with objectives like InfoNCE or triplet loss. During training, semantically related pairs—such as a query and its relevant document—are pulled closer in vector space while unrelated pairs are pushed apart. Hard negatives, passages that look similar but are irrelevant, are especially important for learning fine-grained distinctions.

**Q: Why do you L2-normalize embeddings before computing similarity?**
A: L2 normalization scales every vector to unit length, which makes dot product equivalent to cosine similarity. This removes the effect of vector magnitude and focuses purely on direction in embedding space. In practice, normalized dot products are faster to compute and produce more stable rankings across queries of different lengths.

**Q: When would you choose dense embeddings over sparse or multi-vector approaches?**
A: Dense embeddings are the right default when you need semantic matching, fast approximate search at scale, and a simple single-vector-per-document index. They work well for general-purpose RAG where queries are phrased differently from indexed content. You would add sparse or multi-vector methods when exact keyword matching or token-level precision becomes critical.

## Subtopics

- [The Baseline](./dense-baseline/)

