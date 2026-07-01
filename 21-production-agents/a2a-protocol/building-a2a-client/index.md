---
title: Building an A2A Client
layout: default
---

# Building an A2A Client

[Home](/) · [Module 21](/21-production-agents/) · [A2A (Agent-to-Agent) Protocol](/21-production-agents/a2a-protocol/) · **Building an A2A Client**

---

## Overview

An A2A client discovers remote agents via their Agent Cards, submits tasks, and monitors execution until completion. Clients are typically orchestrator agents or application backends that delegate specialized subtasks to remote experts.

Client responsibilities include fetching and caching Agent Cards, selecting the right agent by skill match, submitting tasks with appropriate input, handling `input-required` responses, and retrieving final artifacts. Retry and timeout logic belongs in the client layer.

Building a client is simpler than a server: you need HTTP calls and task state tracking, not a full agent runtime. Libraries and SDKs (where available) wrap the protocol so orchestrators can delegate with a few lines of code.

## Key Concepts

- Fetch and parse Agent Cards for discovery
- Skill-based agent selection and routing
- Submit tasks with structured input payloads
- Poll or subscribe (SSE) for task status updates
- Handle input-required by sending follow-up messages
- Retrieve and process final artifacts
- Implement retry, timeout, and error handling policies

