---
title: Pydantic Validation Decorators
layout: default
---

# Pydantic Validation Decorators

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Validation Decorators**

---

## Overview

Pydantic validation decorators (@field_validator, @model_validator, @computed_field) provide a declarative way to attach validation and computation logic to model fields. They replace v1's @validator and @root_validator with a cleaner API that supports before/after modes and access to validation context.

Field validators run on individual fields and can transform or reject values. Model validators run on the complete model instance, enabling cross-field validation like checking that end_date > start_date. Computed fields (@computed_field) derive values from other fields without storing them, useful for generating formatted outputs or derived identifiers.

In agent tool schemas, validators ensure LLM-generated parameters satisfy business rules before tool execution. Model validators catch logical inconsistencies across multiple parameters that individual field validation would miss.



## Key Concepts

- **@field_validator**: Decorator for single-field validation with mode='before' or mode='after' control
- **@model_validator(mode='after')**: Whole-model validation after all fields are parsed and coerced
- **@model_validator(mode='before')**: Pre-validation transformation of raw input data
- **@computed_field**: Derived fields calculated from other model fields, included in serialization
- **ValidationInfo context**: Access to field name, config, and partial data during validation
- **Cross-field validation**: Model validators checking relationships between fields
- **Decorator ordering**: Multiple validators on the same field execute in definition order
- **Agent parameter validation**: Ensuring LLM tool call parameters satisfy business rules before execution


