---
title: Pydantic Validators
layout: default
---

# Pydantic Validators

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Validators**

---

## Overview

Pydantic validators enforce custom business rules beyond basic type checking. While type annotations handle "this field must be a string," validators handle "this string must be a valid email domain" or "end_date must be after start_date." In agent systems, validators catch LLM output that is syntactically correct but semantically invalid.

Pydantic v2 provides field_validator for single-field validation and model_validator for cross-field validation. Validators can transform values (mode='before') or check them after type coercion (mode='after'). The @field_validator decorator replaces v1's @validator, and validation runs automatically during model_validate().

Validators are critical for agent reliability. An LLM might return a tool call with a valid JSON structure but invalid business logic-a date in the past, a negative quantity, or an unrecognized enum value. Pydantic validators reject these before they reach tool execution.



## Key Concepts

- **@field_validator decorator**: Validates individual fields with access to the field value and validation info
- **@model_validator decorator**: Validates the entire model, enabling cross-field checks
- **mode='before' vs mode='after'**: Before validators run on raw input; after validators run on coerced types
- **ValidationInfo parameter**: Provides access to field name, data context, and configuration during validation
- **Raising ValidationError**: Validators raise ValueError or AssertionError to reject invalid data
- **Reusable validators**: Shared validation logic extracted into functions used across multiple models
- **LLM output validation**: Catching semantically invalid tool call parameters that pass type checking
- **Validator ordering**: Multiple validators on the same field run in definition order


