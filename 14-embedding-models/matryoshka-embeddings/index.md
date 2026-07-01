---
title: Matryoshka Embeddings (MRL)
layout: default
---

# Matryoshka Embeddings (MRL)

[Home](/) · [Module 14](/14-embedding-models/) · [Matryoshka Embeddings (MRL)](/14-embedding-models/matryoshka-embeddings/)

---

## Overview

Matryoshka Representation Learning (MRL) trains embeddings that remain useful when truncated to smaller dimensions-like nested Russian dolls. This enables a single model to serve multiple latency and storage tiers.

MRL eliminates the need to maintain separate embedding models for different deployment constraints.

## Key Concepts

- Explain Matryoshka embeddings and the nested-doll dimensionality concept
- Describe MRL training with multi-scale dimensionality loss
- Evaluate embedding quality at full and truncated dimensions
- Deploy MRL embeddings with dynamic dimension selection based on latency budget
- Compare MRL against training separate models per dimension
- Integrate MRL embeddings with vector databases supporting variable dimensions

## Topics

- [Matryoshka Embeddings](./matryoshka-embeddings/)
- [How MRL Training Works](./mrl-training/)
- [Using MRL Embeddings in Production](./mrl-in-production/)
