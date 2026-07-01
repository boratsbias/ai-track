---
title: "Building & Deploying LangChain APIs"
layout: default
---

# Building & Deploying LangChain APIs

[Home](/) · [Module 15](/15-langchain-rag/) · [Production, Observability & Security](/15-langchain-rag/production-observability-security/) · **Building & Deploying LangChain APIs**

---

## Overview

Deploying LangChain applications as production APIs involves wrapping LCEL chains in web frameworks, configuring model endpoints, managing dependencies, and setting up the infrastructure for scalable, reliable serving. LangServe provides a FastAPI-based deployment path, while many teams build custom FastAPI or Flask endpoints for greater control.

LangServe automatically generates REST endpoints from LCEL chains: POST for invocation, streaming endpoints for token-by-token output, and OpenAPI documentation. Install with `pip install langserve[all]`, wrap your chain with `add_routes(app, chain, path="/rag")`, and deploy with uvicorn or gunicorn. Playground UI at `/rag/playground` enables interactive testing.

Custom FastAPI deployment offers more control: define request/response Pydantic models, add authentication middleware, implement rate limiting, and configure CORS. The core pattern wraps `chain.ainvoke()` or `chain.astream()` in an async endpoint handler. Streaming responses use `StreamingResponse` with async generators yielding SSE events.

Production deployment considerations include containerization (Docker), environment-based configuration (model selection, API keys, vector store URLs), horizontal scaling with load balancers, and monitoring integration with LangSmith. GPU requirements depend on whether models run locally or via API-most production deployments use hosted LLM APIs and only self-host embedding models.

## Key Concepts

- **LangServe**: FastAPI wrapper auto-generating REST endpoints from LCEL chains with playground UI
- **add_routes()**: Register chain as API endpoint with invoke, stream, and batch routes
- **Custom FastAPI**: Wrap `chain.ainvoke()` in async endpoints with Pydantic request/response models
- **Streaming endpoints**: SSE (Server-Sent Events) for token-by-token streaming to clients
- **Docker deployment**: Containerize chain + dependencies; configure via environment variables
- **Environment config**: Model names, API keys, vector store URLs via env vars for environment portability
- **Authentication**: API key or OAuth middleware on endpoints before chain invocation
- **Scaling**: Stateless chain serving enables horizontal scaling behind load balancers

