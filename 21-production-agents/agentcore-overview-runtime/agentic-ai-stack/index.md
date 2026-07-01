---
title: Agentic AI Stack
layout: default
---

# Agentic AI Stack

[Home](/) · [Module 21](/21-production-agents/) · [AgentCore Overview & Runtime](/21-production-agents/agentcore-overview-runtime/) · **Agentic AI Stack**

---

## Overview

The agentic AI stack layers foundation models, orchestration frameworks, tool protocols, runtime infrastructure, and observability into a coherent production architecture. Understanding these layers helps teams place AgentCore components correctly.

At the base: foundation models (reasoning, generation). Above that: orchestration (LangGraph, Strands) defining agent loops. Tool layer: MCP, custom APIs, code execution. Runtime: AgentCore Runtime for hosting. Cross-cutting: memory, identity, guardrails, observability.

AgentCore maps to the runtime and platform services layer-it does not replace your orchestration framework or model provider. Instead it provides managed execution, scaling, and enterprise integrations that DIY deployments must build themselves.

## Key Concepts

- Layer 1: Foundation models (Bedrock, etc.)
- Layer 2: Orchestration frameworks (LangGraph, Strands)
- Layer 3: Tool protocols (MCP, custom APIs, browsers)
- Layer 4: Runtime and hosting (AgentCore Runtime)
- Cross-cutting: memory, identity, guardrails, observability
- AgentCore covers runtime + managed platform services
- Framework and model choices remain independent

