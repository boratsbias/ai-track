---
title: Pydantic Fields
layout: default
---

# Pydantic Fields

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Fields**

---

## Overview

Pydantic Field() provides fine-grained control over individual model fields beyond what type annotations alone can express. Field descriptors add validation constraints (min/max length, numeric bounds, regex patterns), default values, aliases, and descriptions that propagate into JSON Schema for LLM tool definitions.

Field descriptions are particularly important in agent development-they appear in the JSON Schema sent to the LLM and guide the model on what value to provide for each parameter. A Field(description="ISO 8601 date in YYYY-MM-DD format") helps the LLM produce correctly formatted dates. Constraints like min_length and ge (greater than or equal) enforce validation rules that catch LLM output errors at parse time.

Fields also support default values, default factories for mutable defaults (lists, dicts), and deprecated markers. Understanding Field() is essential for writing tool schemas that LLMs can reliably populate.



## Key Concepts

- **Field() descriptor**: Function providing constraints, defaults, descriptions, and aliases for model fields
- **Description propagation**: Field descriptions appear in JSON Schema, guiding LLM parameter generation
- **Validation constraints**: min_length, max_length, ge, le, pattern (regex) for field validation
- **Default values**: Field(default=...) for simple defaults, Field(default_factory=...) for mutable defaults
- **Field aliases**: Alternative names for serialization/deserialization (useful for camelCase API responses)
- **Required vs. optional**: Fields without defaults are required; Optional[T] or T | None makes fields nullable
- **Examples in schema**: Field(examples=[...]) provides sample values in JSON Schema for LLM guidance
- **Exclude from schema**: Field(exclude=True) or Field(json_schema_extra=...) for custom schema control


