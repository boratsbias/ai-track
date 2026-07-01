---
title: Pydantic Installation
layout: default
---

# Pydantic Installation

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Installation**

---

## Overview

Pydantic is a Python library for data validation and settings management using Python type annotations. It is the de facto standard for defining structured schemas that LLMs populate via function calling and structured output modes. Installation is straightforward via pip or uv, with Pydantic v2 offering significant performance improvements over v1 through a Rust core (pydantic-core).

Pydantic v2 is the recommended version for all new projects. It provides strict type validation, JSON Schema generation (used by OpenAI and Anthropic tool definitions), and seamless integration with FastAPI, LangChain, and agent frameworks. The library validates data at runtime, coercing types where appropriate and raising clear ValidationError exceptions with detailed field-level error messages.

For agent development, Pydantic models serve double duty: they define the schema the LLM must conform to and validate the parsed response before it reaches application logic. This prevents malformed tool calls from causing runtime errors downstream.



## Key Concepts

- **pip install pydantic**: Standard installation; Pydantic v2 is the current major version
- **pydantic-core**: Rust-based validation engine providing 5–50× performance improvement
- **Type annotation driven**: Models defined using standard Python type hints
- **JSON Schema export**: model_json_schema() generates JSON Schema for LLM tool definitions
- **ValidationError**: Detailed exception with field-level error messages for debugging
- **v1 vs v2 migration**: v2 changes Config class to model_config and validator decorators
- **Ecosystem integration**: Native support in FastAPI, LangChain, Instructor, and major LLM SDKs
- **Optional dependencies**: Email validation, dotenv loading, and schema export extras via pip


