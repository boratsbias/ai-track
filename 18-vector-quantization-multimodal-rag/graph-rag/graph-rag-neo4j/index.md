---
title: Building Graph RAG with graph databases like Neo4j
layout: default
---

# Building Graph RAG with graph databases like Neo4j

[Home](/) · [Module 18](/18-vector-quantization-multimodal-rag/) · [Graph RAG](/18-vector-quantization-multimodal-rag/graph-rag/) · **Building Graph RAG with graph databases like Neo4j**

---

## Overview

Graph RAG with Neo4j combines knowledge graph storage with retrieval-augmented generation, enabling multi-hop reasoning over entity relationships that flat vector search cannot capture. Documents are processed to extract entities and relationships, stored as a property graph in Neo4j, and queried at inference time to retrieve structured context alongside vector search results.

Microsoft's GraphRAG approach builds community summaries at multiple hierarchy levels: entities and relationships form the base graph, communities are detected via Leiden clustering, and each community gets an LLM-generated summary. Queries can then retrieve relevant community summaries for global questions ("What are the main themes?") or specific entity neighborhoods for local questions ("What is X related to?").

Neo4j provides the graph database layer with Cypher query language, vector index support (Neo4j 5.x+), and native graph algorithms for community detection. The hybrid of graph traversal and vector search addresses complementary retrieval needs-graphs excel at relational queries while vectors handle semantic similarity.



## Key Concepts

- **Entity-relationship extraction**: LLM-powered extraction of entities and relationships into a knowledge graph
- **Neo4j property graph**: Graph database storing nodes (entities) and edges (relationships) with properties
- **Community detection**: Leiden/Louvain clustering to group related entities into hierarchical communities
- **Community summaries**: LLM-generated summaries at each community level for global, thematic retrieval
- **Cypher queries**: Neo4j's declarative query language for traversing entity neighborhoods and relationship paths
- **Graph + vector hybrid**: Combining graph traversal for relational queries with vector search for semantic similarity
- **Microsoft GraphRAG**: Indexing pipeline building entity graphs, detecting communities, and generating summaries
- **Multi-hop reasoning**: Traversing 2–3 relationship hops to answer questions requiring chained entity connections
- **Neo4j vector index**: Native vector similarity search within Neo4j for hybrid graph-vector retrieval


