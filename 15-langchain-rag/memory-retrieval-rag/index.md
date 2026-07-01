---
title: Memory, Retrieval & RAG
layout: default
---

# Memory, Retrieval & RAG

[Home](/) · [Module 15](/15-langchain-rag/) · [Memory, Retrieval & RAG](/15-langchain-rag/memory-retrieval-rag/)

---

## Overview

RAG is the core LangChain use case: load documents, split into chunks, embed, store in vector databases, and retrieve relevant context at query time. This section covers the full retrieval pipeline plus advanced patterns like agentic RAG.

Retrieval quality determines RAG answer quality-mastering this pipeline is essential for production systems.

## Key Concepts

- Implement conversation memory for multi-turn context management
- Load documents with LangChain document loaders across file types and sources
- Split documents with text splitters tuned for chunk size and overlap
- Configure embedding models and vector stores (Pinecone, Chroma, FAISS)
- Build retrieval chains with similarity search and MMR diversification
- Implement advanced RAG: reranking, hybrid search, and query transformation
- Design agentic RAG pipelines where agents decide when and what to retrieve

## Topics

- [Memory & Conversation History](./memory-conversation-history/)
- [Document Loaders & Text Splitters](./document-loaders-text-splitters/)
- [Embeddings & Vector Stores](./embeddings-vector-stores/)
- [Retrieval & Advanced RAG](./retrieval-advanced-rag/)
- [Agentic RAG & Advanced Pipelines](./agentic-rag-pipelines/)
