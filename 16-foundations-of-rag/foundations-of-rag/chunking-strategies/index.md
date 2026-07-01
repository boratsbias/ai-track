---
title: Chunking Strategies
layout: default
---

# Chunking Strategies

[Home](/) · [Module 16](/16-foundations-of-rag/) · [Foundations of RAG](/16-foundations-of-rag/foundations-of-rag/) · **Chunking Strategies**

---

## Overview

Chunking-the process of splitting documents into retrieval units-is one of the highest-impact decisions in RAG system design. Chunk size, overlap, and splitting strategy directly determine what information is retrievable and how much context the LLM receives for generation. Poor chunking causes both retrieval failures (relevant info split across chunks) and generation failures (insufficient context in retrieved chunks).

Fixed-size chunking splits text at a target token or character count, with optional overlap between adjacent chunks. Simple and predictable, but ignores document structure-a sentence or paragraph may be cut mid-way, losing semantic coherence. Recursive character splitting tries paragraph, sentence, then word boundaries before hard-cutting, producing more natural chunks.

Structure-aware chunking respects document hierarchy: split by sections, headers, or semantic boundaries. Markdown headers, HTML tags, and PDF layout detection guide split points. Semantic chunking uses embedding similarity between consecutive sentences to find natural topic boundaries-group similar sentences, split where similarity drops.

Optimal chunk size depends on content type and query patterns. Technical documentation works well with 256–512 token chunks; legal or narrative text may need 512–1024 tokens. Overlap of 10–20% prevents boundary information loss. Evaluate multiple strategies on domain-specific queries to find the best configuration.

## Code Example

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=512,
    chunk_overlap=64,
    separators=["\n\n", "\n", ". ", " ", ""],
)
chunks = splitter.split_documents(documents)
# Rule of thumb: 256-512 tokens with 10-20% overlap for general docs
```

## Key Concepts

- **Fixed-size chunking**: Split at target token/character count; simple but ignores document structure
- **Recursive splitting**: Try paragraph → sentence → word boundaries before hard cut; more natural chunks
- **Structure-aware chunking**: Split on headers, sections, and layout elements preserving document hierarchy
- **Semantic chunking**: Group sentences by embedding similarity; split at topic transition points
- **Chunk overlap**: 10–20% overlap between adjacent chunks preserves context at boundaries
- **Chunk size tradeoff**: Smaller chunks = precise retrieval; larger chunks = more context for generation
- **Parent-child chunking**: Index small chunks for retrieval; return larger parent context for generation
- **Empirical tuning**: Benchmark retrieval recall at different chunk sizes on domain-specific query sets

## Interview Questions

**Q: Why is chunking one of the highest-impact decisions in RAG design?**
A: Chunking determines the atomic unit of retrieval, so it directly controls what information can be found and how much context the LLM receives. If you split a sentence across two chunks, neither may rank highly for a query about that topic. Poor chunking causes both retrieval misses and generation failures from insufficient context.

**Q: What is the trade-off between smaller and larger chunk sizes?**
A: Smaller chunks—around 256 tokens—give more precise retrieval because each vector represents a focused passage. Larger chunks—512 to 1024 tokens—provide richer context for generation but dilute the embedding signal and may retrieve irrelevant padding. The sweet spot depends on your content type and whether you use parent-child chunking to get both benefits.

**Q: When would you use semantic chunking over fixed-size splitting?**
A: Semantic chunking groups consecutive sentences by embedding similarity and splits where topic transitions occur, producing more coherent retrieval units. It works well for narrative or mixed-topic documents where fixed-size splits would cut mid-thought. The downside is added compute during indexing and less predictable chunk sizes.

**Q: What is parent-child chunking and why is it useful?**
A: You index small child chunks for precise retrieval but return their larger parent chunk for LLM context. This gives you tight semantic matching at search time while preserving surrounding context at generation time. It is especially effective for technical docs where a specific paragraph is relevant but needs section-level context to answer fully.

