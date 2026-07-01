---
title: Tool Executor Loop & Cross-Provider Support
layout: default
---

# Tool Executor Loop & Cross-Provider Support

[Home](/) · [Module 19](/19-agent-foundations/) · [Tool Executor Loop & Cross-Provider Support](/19-agent-foundations/tool-executor-cross-provider/)

---

## Overview

Building agents that work across OpenAI, Anthropic, Google, and local models requires a provider-agnostic tool executor loop. This section covers building the executor from scratch and abstracting provider differences behind a universal contract.

Cross-provider compatibility prevents vendor lock-in and enables model routing in production agents.

## Key Concepts

- Build a tool executor loop: model call → tool parse → execute → result injection → repeat
- Handle provider-specific function calling formats and response structures
- Implement a universal contract that normalizes tool schemas across providers
- Manage iteration limits, timeout handling, and error recovery in the executor loop
- Log tool execution trajectories for debugging and observability
- Test cross-provider compatibility with shared tool suites and benchmark prompts

## Topics

- [Building a Tool Executor Loop from Scratch](./tool-executor-loop/)
- [Function Calling Across Providers](./function-calling-providers/)
- [The Universal Contract](./universal-contract/)
