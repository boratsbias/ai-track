---
title: Function Calling Fundamentals
layout: default
---

# Function Calling Fundamentals

[Home](/) · [Module 19](/19-agent-foundations/) · [Function Calling Fundamentals](/19-agent-foundations/function-calling-fundamentals/)

---

## Overview

Function calling lets LLMs invoke external tools by generating structured JSON arguments matched to predefined schemas. This section covers why function calling exists, how to design robust schemas, and the full request-response lifecycle.

Function calling is the mechanism that transforms chatbots into agents capable of real-world action.

## Key Concepts

- Explain why function calling bridges language understanding and programmatic action
- Design function schemas with clear descriptions, typed parameters, and required fields
- Trace the function calling lifecycle: schema registration, model selection, argument parsing, execution, result injection
- Handle malformed tool calls with validation, retry, and fallback strategies
- Write schema descriptions optimized for LLM tool selection accuracy
- Test function calling with edge cases: missing params, type mismatches, ambiguous intents

## Topics

- [Why Function Calling Exists](./why-function-calling/)
- [Function Schema Design](./function-schema-design/)
- [The Function Calling Request-Response Lifecycle](./function-calling-lifecycle/)
