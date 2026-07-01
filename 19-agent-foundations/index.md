---
title: "Module 19: Agent Foundations: Structured Outputs, Function Calling & MCP"
layout: default
---

# Module 19: Agent Foundations: Structured Outputs, Function Calling & MCP

[Home](/) · **Module 19**

---

## Overview

Agents extend LLMs with the ability to take actions in the world via tool calling, structured outputs, and standardized protocols. This module covers the full agent foundation stack: Pydantic validation, function calling lifecycle, parallel tool execution, cross-provider compatibility, and the Model Context Protocol (MCP).

These primitives are the building blocks for every production agent system-from simple tool-use chatbots to multi-agent orchestrations.

## Key Concepts

- Define Pydantic models for structured LLM outputs with validation and coercion
- Design function schemas that LLMs can reliably invoke across providers
- Implement the tool executor loop: call model, parse tools, execute, feed results back
- Handle parallel function calling and constrained tool choice patterns
- Build cross-provider tool calling with a universal contract abstraction
- Implement MCP servers and clients for standardized tool and context sharing
- Secure agent tool execution with input validation and sandboxing

## Sections

- [Pydantic - Data Validation & Structured Outputs](./pydantic-structured-outputs/)
- [Function Calling Fundamentals](./function-calling-fundamentals/)
- [Parallel Calls, Constrained Choice & Structured Output](./parallel-calls-structured-output/)
- [Tool Executor Loop & Cross-Provider Support](./tool-executor-cross-provider/)
- [MCP (Model Context Protocol)](./mcp/)
