---
title: Function Calling Across Providers
layout: default
---

# Function Calling Across Providers

[Home](/) · [Module 19](/19-agent-foundations/) · [Tool Executor Loop & Cross-Provider Support](/19-agent-foundations/tool-executor-cross-provider/) · **Function Calling Across Providers**

---

## Overview

Each LLM provider implements function calling with different APIs, message formats, and capabilities. Building cross-provider agents requires understanding these differences and wrapping them in a provider abstraction layer. OpenAI uses tools/tool_calls in Chat Completions, Anthropic uses tools/tool_use blocks in Messages API, and Google uses function_declarations/function_call in Gemini API.

Key differences include message format (OpenAI tool messages vs. Anthropic tool_result blocks), parallel call support (all three support it with different syntax), streaming tool calls (OpenAI streams tool call deltas, Anthropic streams tool_use blocks), forced tool choice syntax, and structured output modes. Parameter naming, schema format, and error handling also vary.

Production agents often need provider flexibility for cost optimization, fallback, and model-specific capabilities. A provider abstraction layer normalizes tool definitions, message formats, and response parsing across providers.



## Key Concepts

- **OpenAI tool calling**: tools parameter in Chat Completions, tool_calls in response, tool role messages
- **Anthropic tool use**: tools parameter in Messages API, tool_use content blocks, tool_result responses
- **Google function calling**: function_declarations in Gemini API, function_call parts, function_response parts
- **Message format differences**: Each provider uses different message structures for tool calls and results
- **Streaming differences**: How each provider streams partial tool calls during generation
- **Schema format variations**: Subtle differences in JSON Schema support and parameter naming across providers
- **Provider abstraction layer**: Normalizing tool definitions and message formats for cross-provider compatibility
- **Fallback strategies**: Switching providers when primary is unavailable or for cost optimization


