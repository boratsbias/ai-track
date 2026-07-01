---
title: Pydantic JSON Parsing
layout: default
---

# Pydantic JSON Parsing

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic JSON Parsing**

---

## Overview

Pydantic JSON parsing converts JSON strings and dictionaries into validated model instances, forming the bridge between LLM text output and typed Python objects. LLMs return JSON (in function calling responses or structured output mode), and Pydantic parses that JSON against the model schema, coercing types and validating constraints.

model_validate_json() accepts a JSON string directly, while model_validate() accepts a Python dict. Both perform full validation including type coercion, field validators, and model validators. When parsing fails, ValidationError provides detailed information about which fields failed and why-essential for debugging LLM output issues.

In agent pipelines, JSON parsing is the critical handoff point between the LLM and tool execution. Robust parsing with clear error handling enables retry logic: when validation fails, the error details can be fed back to the LLM for self-correction.



## Key Concepts

- **model_validate_json()**: Parse a JSON string directly into a validated model instance
- **model_validate()**: Parse a Python dict into a validated model instance
- **Type coercion during parsing**: Automatic conversion of compatible types (str "42" → int 42)
- **ValidationError details**: Field-level error messages with error type, input value, and location path
- **Strict mode**: ConfigDict(strict=True) disables type coercion, requiring exact type matches
- **Retry with error feedback**: Feeding ValidationError details back to the LLM for self-correction
- **Partial parsing**: Handling truncated or malformed JSON from LLM output with graceful error recovery
- **JSON Schema round-trip**: Model → JSON Schema → LLM → JSON → Model validation pipeline


