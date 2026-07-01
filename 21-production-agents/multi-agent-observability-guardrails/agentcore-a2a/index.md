---
title: Agent-to-Agent (A2A) Protocol
layout: default
---

# Agent-to-Agent (A2A) Protocol

[Home](/) · [Module 21](/21-production-agents/) · [Multi-Agent, Observability & Guardrails](/21-production-agents/multi-agent-observability-guardrails/) · **Agent-to-Agent (A2A) Protocol**

---

## Overview

AgentCore provides native A2A protocol support, enabling agents deployed on AgentCore Runtime to both serve as A2A servers (accepting delegated tasks) and act as A2A clients (delegating to remote agents).

This integration means AgentCore-managed agents can participate in multi-vendor agent ecosystems without custom adapters. Agent Cards are auto-generated from deployed agent configurations, and task lifecycle is managed by the platform.

Combining AgentCore A2A with Gateway and Identity gives a secure, auditable path for cross-agent delegation within and across AWS accounts and partner systems.

## Key Concepts

- Native A2A server and client support in AgentCore
- Auto-generated Agent Cards for deployed agents
- Managed task lifecycle and state transitions
- Cross-account and cross-vendor agent delegation
- Integrated with Identity for secure delegation
- Gateway routes tool calls; A2A routes agent calls
- Enables participation in open agent ecosystems

