---
title: LangSmith
layout: default
---

# LangSmith

[Home](/) · [Module 21](/21-production-agents/) · [Agent Observability Tools](/21-production-agents/agent-observability-tools/) · **LangSmith**

---

## Overview

LangSmith is LangChain's observability and evaluation platform for LLM applications and agents. It captures traces of every model call, tool invocation, and chain step, giving teams a searchable timeline of how a run unfolded from prompt to final output.

Beyond passive logging, LangSmith supports dataset creation, prompt versioning, and online/offline evaluation. You can annotate production traces, turn failures into regression tests, and compare prompt or model changes against a held-out evaluation set before shipping.

For agent systems, LangSmith's value is correlating multi-step reasoning: which tool was called, with what arguments, and how the model interpreted the result. This makes debugging non-deterministic failures far faster than reading raw API logs.

## Key Concepts

- Distributed tracing for LLM chains, tools, and retrievers
- Run-level metadata: latency, token usage, cost, and error rates
- Dataset and example management for evaluation workflows
- Prompt hub with version control and A/B comparison
- Human feedback and annotation on production traces
- Integration with LangChain and LangGraph runtimes
- Online evaluators and automated scoring pipelines

