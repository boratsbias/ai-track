---
title: AgentCore Observability
layout: default
---

# AgentCore Observability

[Home](/) · [Module 21](/21-production-agents/) · [Multi-Agent, Observability & Guardrails](/21-production-agents/multi-agent-observability-guardrails/) · **AgentCore Observability**

---

## Overview

AgentCore Observability provides tracing, metrics, and logging for agents running on the platform. It captures model calls, tool invocations, memory operations, and gateway requests in a unified timeline viewable in CloudWatch and the AgentCore console.

Agent-specific observability goes beyond generic APM: you need to see prompt content, tool arguments, model reasoning, token usage per step, and latency breakdowns across the agent loop. AgentCore instruments these automatically for supported frameworks.

Production teams use observability data for debugging failures, optimizing prompts, tracking costs, and building evaluation datasets from real traces. Alerting on error rates, latency spikes, and guardrail triggers is essential.

## Key Concepts

- Unified traces: model calls, tools, memory, gateway
- CloudWatch integration for metrics and logs
- Per-step token usage and latency breakdowns
- Prompt and tool argument capture in traces
- Error rate and guardrail trigger alerting
- Trace-to-evaluation-dataset workflows
- Automatic instrumentation for Strands and LangGraph

