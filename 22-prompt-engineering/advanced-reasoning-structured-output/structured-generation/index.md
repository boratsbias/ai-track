---
title: Structured Generation
layout: default
---

# Structured Generation

[Home](/) · [Module 22](/22-prompt-engineering/) · [Advanced Reasoning & Structured Output](/22-prompt-engineering/advanced-reasoning-structured-output/) · **Structured Generation**

---

## Overview

Structured generation (also called constrained decoding or guided generation) forces the model to produce output that conforms to a specified schema-JSON Schema, regex, grammar, or Pydantic model. Unlike prompt-based formatting, the constraint is enforced at the token level.

Frameworks like Outlines, Guidance, and provider-native APIs (OpenAI structured outputs, Anthropic tool use) implement constrained decoding. The model cannot emit tokens that would violate the schema, eliminating parse errors from format drift.

Trade-offs: constrained generation adds latency and may not be available on all models/providers. Complex nested schemas can reduce output quality as the model fights constraints. Use for machine-consumed output; free-form text may be better unconstrained.

## Key Concepts

- Token-level constraints enforce schema compliance
- JSON Schema, regex, grammar, or Pydantic model constraints
- Eliminates format drift and parse errors
- Implemented via Outlines, Guidance, or provider APIs
- Adds latency compared to unconstrained generation
- Complex schemas may reduce output quality
- Best for machine-consumed structured output

