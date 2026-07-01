---
title: Forced and Constrained Tool Choice
layout: default
---

# Forced and Constrained Tool Choice

[Home](/) · [Module 19](/19-agent-foundations/) · [Parallel Calls, Constrained Choice & Structured Output](/19-agent-foundations/parallel-calls-structured-output/) · **Forced and Constrained Tool Choice**

---

## Overview

Forced and constrained tool choice gives developers control over which tools the LLM can call and whether it must call a tool at all. Instead of leaving tool selection entirely to the model, you can force a specific tool, restrict to a subset, or require that the LLM always calls at least one tool.

OpenAI provides tool_choice parameter: "auto" (LLM decides), "required" (must call a tool), "none" (no tools), or {"type": "function", "function": {"name": "specific_tool"}} (force a specific tool). Anthropic offers similar control via tool_choice. Forced tool choice is useful when the user's intent clearly maps to a specific action, in workflow automation where step N always calls tool X, and in testing where you need deterministic tool selection.

Constrained choice reduces LLM decision space, improving reliability and reducing latency. When the agent is in "search mode," restrict to search tools; in "write mode," restrict to creation tools. This pattern is fundamental to agent routing and workflow design.



## Key Concepts

- **tool_choice: "auto"**: LLM freely decides whether and which tool to call (default behavior)
- **tool_choice: "required"**: LLM must call at least one tool, cannot respond with text alone
- **tool_choice: "none"**: Disable tool calling for this request; LLM responds with text only
- **Forced specific tool**: tool_choice set to a specific function name, bypassing LLM tool selection
- **Tool subset filtering**: Sending only relevant tools based on agent state, reducing decision space
- **Workflow automation**: Forcing specific tools at specific workflow steps for deterministic behavior
- **Anthropic tool_choice**: Similar controls via tool_choice parameter in Anthropic Messages API
- **Testing and debugging**: Forcing specific tools to test individual tool execution paths


