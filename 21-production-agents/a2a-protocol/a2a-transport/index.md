---
title: A2A Transport
layout: default
---

# A2A Transport

[Home](/) · [Module 21](/21-production-agents/) · [A2A (Agent-to-Agent) Protocol](/21-production-agents/a2a-protocol/) · **A2A Transport**

---

## Overview

A2A transport is built on HTTP/HTTPS with JSON request and response bodies. Core operations include sending a message to create or update a task, querying task status, and retrieving artifacts. Authentication follows standard HTTP mechanisms (Bearer tokens, mTLS).

For latency-sensitive or long-running work, A2A supports Server-Sent Events (SSE) for streaming task updates to clients without repeated polling. This is critical when agents produce incremental results over minutes-long executions.

Transport is intentionally simple to maximize interoperability. Any language or framework that can serve HTTP can implement an A2A server, lowering the barrier for existing agent deployments to join an A2A ecosystem.

## Key Concepts

- HTTP/HTTPS with JSON payloads as primary transport
- RESTful endpoints for task CRUD and messaging
- Server-Sent Events for streaming task updates
- Standard HTTP authentication (Bearer, mTLS)
- Polling fallback when streaming is unavailable
- Content negotiation for text, file, and structured parts
- Language-agnostic: any HTTP server can comply

