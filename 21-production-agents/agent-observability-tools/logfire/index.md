---
title: Logfire
layout: default
---

# Logfire

[Home](/) · [Module 21](/21-production-agents/) · [Agent Observability Tools](/21-production-agents/agent-observability-tools/) · **Logfire**

---

## Overview

Logfire is Pydantic's observability platform built on OpenTelemetry. It provides structured logging and tracing designed for Python applications, with first-class support for Pydantic AI agents and async workloads.

Unlike generic APM tools, Logfire understands Pydantic models and validation events, so you can see when schema mismatches or tool argument errors occur in agent loops. Traces nest naturally: agent → model call → tool execution → sub-agent.

Logfire emphasizes developer ergonomics: minimal instrumentation via decorators or context managers, live tailing in a web UI, and SQL queries over trace data. This lowers the barrier to observability for small teams shipping agents without a dedicated platform team.

## Key Concepts

- OpenTelemetry-native traces, spans, and structured logs
- Pydantic model validation events in trace timelines
- Async-friendly instrumentation for agent runtimes
- Live tail and SQL-based trace exploration
- Automatic capture of HTTP and LLM client calls
- Correlation IDs linking user sessions to agent runs
- Low-overhead instrumentation via decorators

