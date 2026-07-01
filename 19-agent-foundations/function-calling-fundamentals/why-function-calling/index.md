---
title: Why Function Calling Exists
layout: default
---

# Why Function Calling Exists

[Home](/) · [Module 19](/19-agent-foundations/) · [Function Calling Fundamentals](/19-agent-foundations/function-calling-fundamentals/) · **Why Function Calling Exists**

---

## Overview

Function calling (tool use) enables LLMs to interact with external systems by generating structured JSON requests that match predefined tool schemas. Instead of hoping the LLM outputs parseable text, function calling constrains the model to produce valid, typed parameters that your application executes deterministically.

Before function calling, developers parsed free-form LLM text with regex and prayed for valid JSON. Function calling formalizes the contract: you define tools with JSON Schema parameters, the LLM selects a tool and fills its parameters, and your application executes the tool and returns results. This loop-call, execute, return-is the foundation of all LLM agents.

Function calling transforms LLMs from text generators into action-takers. Search databases, send emails, create tickets, run code, query APIs-any operation expressible as a function can become a tool. The LLM handles reasoning about which tool to use and with what parameters; your code handles execution and error handling.



## Key Concepts

- **Tool definition**: JSON Schema describing a function's name, description, and parameters sent to the LLM
- **Tool selection**: LLM chooses which tool to call (or none) based on the user's request
- **Structured parameters**: LLM generates JSON parameters matching the tool's schema, not free-form text
- **Tool execution loop**: LLM calls tool → application executes → result returned to LLM → LLM continues
- **Deterministic execution**: Application code, not the LLM, executes tools for reliability and security
- **Multi-tool agents**: LLMs can choose among many tools, enabling complex multi-step workflows
- **Provider support**: OpenAI, Anthropic, Google, and open-source models all support function/tool calling
- **Beyond text generation**: Function calling is the mechanism that makes LLMs useful as agent backbones


