---
title: Building Your First Agent with Strands Agents Framework
layout: default
---

# Building Your First Agent with Strands Agents Framework

[Home](/) · [Module 21](/21-production-agents/) · [Building & Integrating Agents](/21-production-agents/building-integrating-agents/) · **Building Your First Agent with Strands Agents Framework**

---

## Overview

Strands Agents is AWS's open-source agent framework optimized for building agents that run on AgentCore. It provides a Python SDK with primitives for tool calling, multi-agent orchestration, and Bedrock model integration.

Strands emphasizes simplicity: define an agent with a model, system prompt, and tools; the framework handles the ReAct loop, streaming, and error recovery. It integrates natively with AgentCore services for memory, gateway, and deployment.

For teams already on AWS, Strands reduces glue code between agent logic and platform services. It supports single agents, supervisor patterns, and handoff-based multi-agent workflows without requiring a separate graph definition language.

## Key Concepts

- AWS open-source Python agent framework
- Native Bedrock model and AgentCore integration
- Built-in ReAct loop with tool calling and streaming
- Multi-agent patterns: supervisor, handoff, parallel
- Simplified deployment to AgentCore Runtime
- Tool definition via decorators and type hints
- Lower ceremony than graph-based frameworks for simple agents

