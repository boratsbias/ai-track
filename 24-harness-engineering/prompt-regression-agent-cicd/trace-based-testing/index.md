---
title: Trace-Based Testing
layout: default
---

# Trace-Based Testing

[Home](/) · [Module 24](/24-harness-engineering/) · [Prompt Regression, Trace-Based Testing & Agent CI/CD](/24-harness-engineering/prompt-regression-agent-cicd/) · **Trace-Based Testing**

---

## Overview

Trace-based testing evaluates agent behavior by asserting on execution traces-the sequence of model calls, tool invocations, and state transitions-rather than just final outputs. This catches bugs where the answer is right but the path was wrong.

Assertions on traces: correct tool was called, arguments match expected schema, call order is valid, no unauthorized tools invoked, latency per step within bounds. Trace testing is essential for agents where the process matters as much as the result.

Implementation: capture traces via observability platforms (LangSmith, Logfire), define trace assertion rules, and run against eval datasets. Regression on traces detects when a prompt change causes the agent to call the wrong API even if the final answer looks fine.

## Key Concepts

- Assert on execution traces, not just final outputs
- Catches correct answer via wrong path bugs
- Assertions: tool called, args valid, order correct, authorized only
- Latency and token bounds per step
- Traces captured via LangSmith, Logfire, or custom instrumentation
- Detects wrong API calls with plausible final answers
- Process correctness matters as much as outcome

