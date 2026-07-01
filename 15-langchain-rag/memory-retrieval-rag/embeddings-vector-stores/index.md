---
title: "Embeddings & Vector Stores"
layout: default
---

# Embeddings & Vector Stores

[Home](/) · [Module 15](/15-langchain-rag/) · [Memory, Retrieval & RAG](/15-langchain-rag/memory-retrieval-rag/) · **Embeddings & Vector Stores**

---

## Overview

Embeddings and vector stores form the indexing and search backbone of LangChain RAG systems. Embedding models convert text chunks into dense vectors, and vector stores persist these vectors with efficient similarity search capabilities. LangChain abstracts both layers behind consistent interfaces that work across providers.

The `Embeddings` interface defines two methods: `embed_documents(texts)` for batch-encoding corpus chunks and `embed_query(text)` for encoding search queries. Some models use asymmetric encoding-different prefixes or processing for queries vs. documents (e.g., E5's "query:" / "passage:" prefixes). LangChain integrations cover OpenAI, Cohere, HuggingFace, Nomic, and other providers.

Vector stores implement `add_documents()`, `similarity_search()`, and `as_retriever()`. The retriever interface wraps similarity search with configurable `search_type` (similarity, MMR, similarity_score_threshold) and `search_kwargs` (k, filter, fetch_k). This retriever plugs directly into LCEL chains and agent tools.

Choosing the right embedding model and vector store combination depends on scale, latency requirements, and deployment constraints. Prototype with Chroma (local, zero-config), deploy to Pinecone or Qdrant (managed, scalable), or use pgvector (PostgreSQL extension) when you want vectors alongside relational data.

## Key Concepts

- **Embeddings interface**: `embed_documents()` for corpus, `embed_query()` for search; may use asymmetric encoding
- **VectorStore interface**: `add_documents`, `similarity_search`, `as_retriever` across all backends
- **as_retriever()**: Converts vector store to Retriever with configurable search type and parameters
- **MMR search**: Maximal Marginal Relevance balances relevance with diversity in returned results
- **Metadata filtering**: Filter search by metadata fields (source, date, category) alongside vector similarity
- **Chroma**: Local, in-memory/disk vector store ideal for prototyping and small corpora
- **Pinecone/Qdrant/Weaviate**: Managed vector databases for production scale (millions+ vectors)
- **pgvector**: PostgreSQL extension enabling vector search alongside relational data in one database

