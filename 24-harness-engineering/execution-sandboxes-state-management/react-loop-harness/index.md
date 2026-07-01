---
title: ReAct Loop Harness Patterns
layout: default
---

# ReAct Loop Harness Patterns

[Home](/) · [Module 24](/24-harness-engineering/) · [Execution Sandboxes, State Management & Agent Harness Patterns](/24-harness-engineering/execution-sandboxes-state-management/) · **ReAct Loop Harness Patterns**

---

## Overview

The ReAct (Reasoning + Acting) loop is the core execution pattern for tool-using agents: think → act (tool call) → observe (tool result) → repeat. A ReAct loop harness wraps this pattern with iteration limits, error handling, and observability.

Harness responsibilities: enforce max iteration count (prevent infinite loops), capture each think/act/observe cycle as a trace step, handle tool failures gracefully, and provide termination conditions (task complete, budget exhausted, error threshold).

Testing ReAct harnesses: verify correct tool selection, argument formatting, result interpretation, and termination. Mock tools in eval to control observations and test agent reasoning in isolation from external services.

## Key Concepts

- Think → act (tool call) → observe → repeat loop
- Enforce max iterations to prevent infinite loops
- Capture each cycle as a trace step for observability
- Graceful tool failure handling and retry logic
- Termination: task complete, budget exhausted, error threshold
- Mock tools in eval for controlled observations
- Test tool selection, arguments, and result interpretation

