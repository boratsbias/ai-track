---
title: Pydantic Nested Models
layout: default
---

# Pydantic Nested Models

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Nested Models**

---

## Overview

Nested models allow Pydantic models to contain other Pydantic models as fields, enabling complex hierarchical schemas for agent tool definitions. A SearchToolParams model might contain a Filters sub-model with date ranges and categories, which itself contains a Pagination sub-model-mirroring the nested structure of real API parameters.

Nested models validate recursively: when the outer model is validated, each nested model field is validated against its own schema. JSON Schema generation flattens the hierarchy into a nested JSON Schema document that LLM providers use for tool definitions. LLMs generally handle nested schemas well, especially when field descriptions guide the structure.

Deep nesting (3+ levels) can challenge LLM output reliability. Flattening deeply nested schemas or breaking complex tools into multiple simpler tools often improves agent success rates.



## Key Concepts

- **Model composition**: Using Pydantic models as field types within other models for hierarchical schemas
- **Recursive validation**: Nested models validated automatically when the parent model is validated
- **Nested JSON Schema**: Schema generation produces nested JSON Schema documents for LLM tool definitions
- **List of models**: list[SubModel] and Optional[SubModel] for collections and nullable nested objects
- **Self-referential models**: Models referencing themselves (tree structures) using model_rebuild()
- **Flattening vs. nesting**: Trade-off between schema expressiveness and LLM output reliability
- **Union types in nesting**: Optional nested models and discriminated unions for polymorphic parameters
- **Depth limits for LLMs**: Keeping nesting to 2–3 levels for reliable LLM structured output


