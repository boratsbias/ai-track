---
title: LangGraph Platform
layout: default
---

# LangGraph Platform

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **LangGraph Platform**

---

## Overview

LangGraph Platform is the managed deployment and infrastructure layer for production LangGraph applications. It provides hosted graph execution, persistent checkpointing, HTTP API endpoints for graph invocation, built-in authentication, and LangGraph Studio-a visual IDE for debugging, testing, and monitoring agent workflows.

The platform deploys graphs as containerized services with auto-scaling, health checks, and version management. Each deployed graph gets REST API endpoints for invoke and stream operations, with thread management for multi-turn conversations. LangGraph Studio connects to deployed graphs for visual debugging-stepping through node execution, inspecting state at each checkpoint, and replaying from any point.

LangGraph Platform is designed for teams moving from prototype agents to production services. It handles the infrastructure concerns-scaling, persistence, monitoring, authentication-so developers focus on graph logic. Self-hosted deployment is also supported via Docker for organizations with specific compliance or infrastructure requirements.



## Key Concepts

- **Managed graph deployment**: Hosting LangGraph applications as scalable, containerized services
- **HTTP API endpoints**: REST APIs for invoke, stream, and thread management on deployed graphs
- **LangGraph Studio**: Visual IDE for debugging, testing, and monitoring agent workflows
- **Persistent checkpointing**: Production-grade checkpoint storage with PostgreSQL backend
- **Authentication and authorization**: Built-in auth for securing deployed graph APIs
- **Auto-scaling**: Automatic scaling based on request volume for production workloads
- **Version management**: Deploying and rolling back graph versions without downtime
- **Self-hosted option**: Docker-based deployment for organizations with compliance or infrastructure requirements


