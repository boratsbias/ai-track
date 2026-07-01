---
title: Parallel Function Calling
layout: default
---

# Parallel Function Calling

[Home](/) · [Module 19](/19-agent-foundations/) · [Parallel Calls, Constrained Choice & Structured Output](/19-agent-foundations/parallel-calls-structured-output/) · **Parallel Function Calling**

---

## Overview

Parallel function calling allows LLMs to request multiple tool executions in a single response, rather than one tool call per turn. When a user asks "What's the weather in NYC and Tokyo?", the LLM can call get_weather(city="NYC") and get_weather(city="Tokyo") simultaneously, cutting latency roughly in half compared to sequential calls.

OpenAI, Anthropic, and Google all support parallel tool calls in their APIs. The LLM returns multiple tool_use blocks in one response, and the application executes all requested tools (ideally concurrently) before returning all results in the next message turn. This is distinct from sequential multi-step calling where each tool result informs the next tool choice.

Parallel calling requires the application to handle multiple tool calls per response, execute them concurrently (asyncio.gather, thread pools), and return all results before the next LLM call. Tools must be independent-parallel calls don't work when one tool's output is needed as another's input.



## Key Concepts

- **Multiple tool calls per response**: LLM returns several tool_use blocks in a single API response
- **Concurrent execution**: Running independent tool calls in parallel with asyncio or thread pools
- **Latency reduction**: Parallel execution cuts total wait time compared to sequential one-at-a-time calls
- **Independence requirement**: Parallel tools must not depend on each other's outputs
- **Result aggregation**: Collecting all tool results into a single message turn for the LLM
- **Provider support**: OpenAI (parallel_tool_calls param), Anthropic, and Gemini all support parallel calling
- **Error handling in parallel**: Individual tool failures shouldn't block other parallel tool executions
- **When to use parallel vs. sequential**: Parallel for independent lookups; sequential when outputs chain together


