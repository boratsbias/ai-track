---
title: Structured Output vs Function Calling
layout: default
---

# Structured Output vs Function Calling

[Home](/) · [Module 19](/19-agent-foundations/) · [Parallel Calls, Constrained Choice & Structured Output](/19-agent-foundations/parallel-calls-structured-output/) · **Structured Output vs Function Calling**

---

## Overview

Structured output and function calling are two mechanisms for getting typed JSON from LLMs, and understanding their differences is critical for agent architecture. Function calling is interactive-the LLM chooses whether to call a tool, which tool, and when-while structured output forces the LLM to respond in a specific JSON schema every time.

Structured output mode (OpenAI's response_format, Anthropic's output_config) constrains the LLM's final text response to match a JSON Schema. The model cannot call tools; it must produce a response matching the schema. This is ideal for extraction, classification, and formatting tasks where you always want the same output structure.

Function calling is ideal for agent workflows where the LLM needs to decide what actions to take. Structured output is ideal for data extraction and formatting. Many agent systems use both: function calling for the action loop and structured output for the final formatted response.



## Key Concepts

- **Function calling**: Interactive tool selection and execution; LLM decides whether and which tools to call
- **Structured output**: LLM response constrained to a JSON Schema; no tool selection or execution
- **response_format parameter**: OpenAI's structured output mode using JSON Schema or Pydantic model
- **When to use structured output**: Data extraction, classification, formatting-always the same output shape
- **When to use function calling**: Agent workflows requiring dynamic tool selection and multi-step actions
- **Combining both**: Function calling for the action loop, structured output for the final formatted response
- **Reliability comparison**: Structured output has higher schema compliance; function calling offers more flexibility
- **Provider terminology**: OpenAI (response_format vs tools), Anthropic (output_config vs tools), Google (response_schema vs function_declarations)

## Interview Questions

**Q: What is the fundamental difference between structured output and function calling?**
A: Structured output forces every response to match a fixed JSON Schema—the model cannot choose actions or call external tools. Function calling is interactive: the model decides whether to invoke tools, which ones, and when. One is for shaped answers; the other is for agentic workflows.

**Q: When would you choose structured output over function calling?**
A: Use structured output for extraction, classification, and formatting tasks where you always want the same output shape—parsing invoices, tagging support tickets, returning a typed API response. You don't need tool selection; you need reliable schema compliance on every call.

**Q: Can an agent system use both in the same pipeline?**
A: Yes, and many production systems do. Function calling drives the action loop—search, compute, fetch—while structured output formats the final response into a validated schema for downstream consumers. Each mechanism fits a different stage of the workflow.

**Q: Which approach is more reliable for strict schema compliance?**
A: Structured output generally achieves higher compliance because the model's entire response is constrained to the schema. Function calling adds flexibility for multi-step reasoning but introduces more degrees of freedom—the model might skip tools, pick the wrong one, or pass invalid arguments.


