---
title: Pydantic Type Coercion
layout: default
---

# Pydantic Type Coercion

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Type Coercion**

---

## Overview

Pydantic type coercion automatically converts input values to the declared field types during validation. When an LLM returns "count": "5" (string) for an int field, Pydantic coerces it to integer 5. This lenient parsing is essential for LLM outputs, which frequently return correct values in slightly wrong types.

Coercion rules cover common conversions: strings to numbers, strings to booleans ("true"/"false"), strings to dates/datetimes (ISO format), lists from single values, and enum validation from string values. Strict mode (ConfigDict(strict=True)) disables all coercion, requiring exact type matches-useful when you need to detect LLM type errors rather than silently fix them.

Understanding coercion behavior prevents subtle bugs. An LLM returning "enabled": "false" (string) coerces to False when the field is typed as bool, because Pydantic handles the string-to-bool conversion correctly.



## Key Concepts

- **Automatic type coercion**: Converting compatible input types to declared field types during validation
- **String to numeric**: "42" → 42, "3.14" → 3.14 for int and float fields
- **String to boolean**: "true"/"1"/"yes" → True, "false"/"0"/"no" → False
- **String to datetime**: ISO 8601 strings parsed into datetime objects automatically
- **Enum coercion**: String values validated and converted to enum members
- **Strict mode**: ConfigDict(strict=True) rejects type mismatches instead of coercing
- **LLM type sloppiness**: LLMs frequently return numbers as strings; coercion handles this gracefully
- **Coercion vs. validation failure**: Understanding when Pydantic coerces vs. raises ValidationError


