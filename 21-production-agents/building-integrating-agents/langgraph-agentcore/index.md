---
title: Integrating LangGraph with AgentCore
layout: default
---

# Integrating LangGraph with AgentCore

[Home](/) · [Module 21](/21-production-agents/) · [Building & Integrating Agents](/21-production-agents/building-integrating-agents/) · **Integrating LangGraph with AgentCore**

---

## Overview

LangGraph is a graph-based agent orchestration framework that models agent workflows as state machines with nodes, edges, and conditional routing. Integrating LangGraph with AgentCore Runtime brings graph-defined agents to managed AWS infrastructure.

The integration pattern packages a LangGraph compiled graph as an AgentCore-deployable service. AgentCore handles hosting, session persistence, and platform services while LangGraph manages the agent's internal state transitions and tool routing logic.

LangGraph excels at complex workflows: branching, human-in-the-loop interrupts, parallel tool calls, and multi-agent subgraphs. AgentCore provides the production shell-scaling, security, memory, and observability-around the graph.

## Key Concepts

- LangGraph graphs deployable on AgentCore Runtime
- Graph nodes map to agent steps; edges define routing
- AgentCore manages hosting, sessions, and platform services
- Supports interrupts, checkpointing, and human-in-the-loop
- Combines LangGraph flexibility with AWS managed infra
- State persistence via LangGraph checkpointers + AgentCore Memory
- Ideal for complex, branching agent workflows

