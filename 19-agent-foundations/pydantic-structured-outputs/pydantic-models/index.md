---
title: Pydantic Models
layout: default
---

# Pydantic Models

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Models**

---

## Overview

Pydantic models are Python classes that inherit from BaseModel and define typed fields with validation rules. They serve as the contract between LLM structured outputs and application code-define a model, pass its JSON Schema to the LLM, parse the response back into a validated model instance. This pattern is foundational to reliable agent tool calling.

Models support default values, optional fields, nested models, computed fields, and model-level configuration. The BaseModel class automatically generates __init__, __repr__, and dict/JSON serialization methods. Field definitions use type annotations with optional Field() descriptors for constraints like min/max length, regex patterns, and descriptions that appear in JSON Schema.

In agent systems, each tool's input and output schema is typically a Pydantic model. The model's JSON Schema is sent to the LLM as the tool definition, and the LLM's response is parsed and validated against the same model before execution.



## Code Example

```python
from pydantic import BaseModel, Field

class SearchResult(BaseModel):
    title: str = Field(description="Document title")
    score: float = Field(ge=0, le=1)
    snippet: str

class AgentResponse(BaseModel):
    answer: str
    sources: list[SearchResult]
    confidence: float
```

## Key Concepts

- **BaseModel inheritance**: All Pydantic models inherit from BaseModel for validation and serialization
- **Field type annotations**: Typed fields using Python hints (str, int, list, Optional, Union)
- **model_validate()**: Parse and validate data from dicts, JSON strings, or other objects
- **model_dump()**: Serialize model instances to dicts (replaces v1's .dict() method)
- **JSON Schema generation**: model_json_schema() produces JSON Schema for LLM tool definitions
- **Model configuration**: model_config dict controls validation behavior (strict mode, extra fields)
- **Tool schema definition**: Pydantic models define the input schema for LLM function calling tools
- **Immutable models**: ConfigDict(frozen=True) creates immutable instances safe for hashing


