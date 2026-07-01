---
title: The Universal Contract
layout: default
---

# The Universal Contract

[Home](/) · [Module 19](/19-agent-foundations/) · [Tool Executor Loop & Cross-Provider Support](/19-agent-foundations/tool-executor-cross-provider/) · **The Universal Contract**

---

## Overview

The universal contract defines a provider-agnostic interface for tool definitions, message formats, and execution results that enables cross-provider agent code. Instead of writing OpenAI-specific or Anthropic-specific agent logic, you define tools and handle responses through a normalized contract that adapters translate to each provider's native format.

The contract typically includes: a ToolDefinition (name, description, parameters schema), a Message format (role, content, tool_calls, tool_results), a ToolCall (id, name, arguments), and a ToolResult (call_id, content, is_error). Provider adapters convert between this universal format and provider-native API calls.

Libraries like LiteLLM, Instructor, and LangChain implement universal contracts with varying levels of abstraction. Building your own contract layer gives maximum control but requires maintaining adapters as provider APIs evolve.



## Key Concepts

- **ToolDefinition**: Provider-agnostic tool schema (name, description, parameters) as the universal tool format
- **Normalized messages**: Common message format (role, content, tool_calls) translated by provider adapters
- **ToolCall / ToolResult**: Standard structures for tool call requests and execution results
- **Provider adapters**: Translation layers converting universal format to/from OpenAI, Anthropic, Google APIs
- **LiteLLM**: Popular library providing unified LLM API across 100+ providers with tool calling support
- **Instructor**: Structured output library with provider-agnostic Pydantic model validation
- **Schema normalization**: Converting Pydantic models to each provider's expected JSON Schema format
- **Adapter maintenance**: Keeping adapters updated as provider APIs add features or change formats


