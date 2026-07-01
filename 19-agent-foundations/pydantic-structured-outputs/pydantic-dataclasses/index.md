---
title: Pydantic Dataclasses
layout: default
---

# Pydantic Dataclasses

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Dataclasses**

---

## Overview

Pydantic dataclasses combine Python's standard @dataclass decorator with Pydantic validation, offering a lighter alternative to BaseModel for simple data containers. The @pydantic.dataclasses.dataclass decorator adds validation, serialization, and JSON Schema generation to standard dataclasses while preserving dataclass semantics like field ordering and inheritance.

Pydantic dataclasses are useful when you need validated data structures without the full BaseModel feature set-no model_config, no model validators, but with field validation and type coercion. They integrate with existing dataclass-based codebases and can be converted to BaseModel when more features are needed.

In agent development, dataclasses work well for simple tool parameter schemas with straightforward field types and no cross-field validation. For complex tool schemas with nested models and custom validators, BaseModel is preferred.



## Key Concepts

- **@pydantic.dataclasses.dataclass**: Decorator adding Pydantic validation to standard Python dataclasses
- **Lighter than BaseModel**: Simpler API for data containers that don't need full model features
- **Field validation**: Individual field types and constraints validated on instantiation
- **Standard dataclass features**: Field ordering, defaults, post-init, and inheritance preserved
- **Conversion to BaseModel**: Utilities for upgrading dataclasses when more features are needed
- **JSON Schema support**: Dataclasses generate JSON Schema for LLM tool definitions
- **When to use dataclasses vs BaseModel**: Dataclasses for simple schemas; BaseModel for complex validation
- **Config via config parameter**: dataclass(config=ConfigDict(...)) for validation behavior control


