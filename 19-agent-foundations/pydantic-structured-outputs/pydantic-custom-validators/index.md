---
title: Pydantic Custom Validators
layout: default
---

# Pydantic Custom Validators

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Custom Validators**

---

## Overview

Custom validators extend Pydantic's built-in validation with domain-specific logic that cannot be expressed through type annotations and Field constraints alone. They handle complex business rules, external validation (API lookups, database checks), and data transformation that standard validators don't cover.

Custom validators are implemented as methods decorated with @field_validator or @model_validator, or as standalone functions passed to AfterValidator and BeforeValidator type annotations. The Annotated pattern (Annotated[str, AfterValidator(my_func)]) enables reusable validators that can be applied across multiple models and fields.

For agent systems, custom validators are the safety net between LLM output and tool execution. They verify that a stock ticker symbol exists, a user ID is valid in the database, or a file path is within allowed directories-checks that no amount of prompt engineering can guarantee.



## Key Concepts

- **AfterValidator / BeforeValidator**: Annotated type wrappers for reusable standalone validation functions
- **Annotated pattern**: Annotated[str, AfterValidator(validate_email)] applies custom validation to type annotations
- **External validation**: Validators that call APIs, databases, or file systems to verify field values
- **Reusable validator functions**: Shared validation logic applied across multiple models via Annotated types
- **Validation context passing**: Using ValidationInfo.context to pass runtime data to validators
- **Async validators**: Pydantic v2 supports async validation for I/O-bound checks
- **Domain-specific rules**: Business logic validation that type annotations alone cannot express
- **Agent safety validators**: Checking tool parameters against allowed values, paths, and permissions


