---
title: PageIndex
layout: default
---

# PageIndex

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Vectorless RAG](/18-vector-quantization-multimodal-rag/vectorless-rag/) · **PageIndex**

---

## Overview

PageIndex represents the vectorless RAG paradigm where documents are indexed by their natural structure-sections, pages, and headings-rather than embedding chunks into a vector database. Instead of semantic similarity search, retrieval navigates a tree index built from the document's table of contents and section hierarchy, using LLM reasoning to select relevant sections.

The approach leverages the observation that many documents (especially structured ones like manuals, reports, and textbooks) already have an implicit navigational structure. An LLM can reason over this tree index much like a human scanning a table of contents, selecting promising sections, and drilling into subsections until finding the answer.

Vectorless RAG eliminates embedding costs, vector database infrastructure, and chunking decisions entirely. It excels for well-structured documents with clear hierarchies but struggles with unstructured content, cross-document synthesis, and semantic queries that don't map to section titles. PageIndex and similar approaches are complementary to vector RAG rather than replacements.



## Key Concepts

- **Structure-based indexing**: Building a tree index from document headings and sections instead of vector embeddings
- **LLM-guided navigation**: Model reasons over the tree index to select and drill into relevant sections
- **No embedding required**: Eliminates embedding model costs, vector database infrastructure, and chunking pipeline
- **Table-of-contents retrieval**: Using document hierarchy as a natural retrieval index for structured content
- **Tree search strategies**: Breadth-first or depth-first traversal guided by LLM relevance judgments
- **Zero chunking decisions**: Document structure determines retrieval units automatically
- **Complementary to vector RAG**: Best for structured documents; vector search needed for unstructured queries
- **Cost profile**: Higher per-query LLM cost but zero indexing infrastructure cost


