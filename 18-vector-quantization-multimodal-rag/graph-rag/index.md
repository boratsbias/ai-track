---
title: Graph RAG
layout: default
---

# Graph RAG

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Graph RAG](/18-vector-quantization-multimodal-rag/graph-rag/)

---

## Overview

Graph RAG augments vector retrieval with knowledge graph traversal, enabling multi-hop reasoning over entity relationships. This is especially powerful for domains with rich relational structure-legal, medical, financial.

Graph RAG addresses queries that require connecting facts across multiple documents and entities.

## Key Concepts

- Explain when graph structure adds value over flat vector retrieval
- Build knowledge graphs from unstructured documents with entity and relation extraction
- Implement graph RAG retrieval with Neo4j and vector-graph hybrid search
- Combine community detection and graph summarization for global context
- Handle multi-hop queries that traverse entity relationships
- Evaluate graph RAG against vanilla RAG on relational query benchmarks

## Topics

- [Building Graph RAG with graph databases like Neo4j](./graph-rag-neo4j/)
