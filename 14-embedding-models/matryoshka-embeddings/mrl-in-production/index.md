---
title: Using MRL Embeddings in Production
layout: default
---

# Using MRL Embeddings in Production

[Home](/) · [Module 14](/14-embedding-models/) · [Matryoshka Embeddings (MRL)](/14-embedding-models/matryoshka-embeddings/) · **Using MRL Embeddings in Production**

---

## Overview

Deploying MRL embeddings in production requires thoughtful decisions about which dimensions to use at each pipeline stage, how to configure vector database indexes for truncated search, and how to monitor quality across dimension tiers. The core advantage-flexible dimensionality from a single model and index-simplifies operations but introduces new configuration choices.

Index configuration depends on your vector database. Some databases (Qdrant, Pinecone) support storing full-dimension vectors while querying with truncated dimensions via metadata filters or dimension parameters. Others require separate collections per dimension tier, partially negating MRL's index-unification benefit. Verify your database's MRL support before committing to the architecture.

Production patterns include tiered search (low-dim filter → high-dim rescore), adaptive dimension selection (use lower dimensions during peak load), and cost-optimized storage (store full dims on hot data, truncated on cold archives). Monitor recall@k at each dimension tier on a golden query set to detect model drift or data distribution shifts.

When migrating to MRL models, plan for a full re-index since MRL-trained embeddings are not compatible with standard models at truncated dimensions. Benchmark recall at your chosen dimension tiers against your current float32 baseline before switching production traffic.

## Key Concepts

- **Index configuration**: Verify vector DB supports dimension truncation queries on stored full-dimension vectors
- **Tiered search pattern**: 64-dim ANN search → 256-dim rescore top-1000 → cross-encoder rerank top-100
- **Adaptive dimensions**: Dynamically reduce dimensions during high load; restore full dims during normal traffic
- **Migration planning**: MRL models require full corpus re-embedding; not compatible with truncated standard embeddings
- **Monitoring**: Track recall@k, latency p50/p99, and cost per query at each dimension tier
- **Golden query set**: Maintain labeled query-document pairs for continuous quality monitoring across dimensions
- **Cold/warm tiering**: Full dimensions for frequently accessed documents; truncated for archival data
- **Cost modeling**: Calculate storage, compute, and latency savings at each dimension tier for your corpus size

