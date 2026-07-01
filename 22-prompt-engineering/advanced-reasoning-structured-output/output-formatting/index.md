---
title: Output Formatting
layout: default
---

# Output Formatting

[Home](/) · [Module 22](/22-prompt-engineering/) · [Advanced Reasoning & Structured Output](/22-prompt-engineering/advanced-reasoning-structured-output/) · **Output Formatting**

---

## Overview

Output formatting instructs the model to produce responses in a specific structure-JSON, XML, markdown tables, bullet lists, or custom schemas. Precise formatting is essential when model output feeds downstream parsers, APIs, or UI components.

Techniques include: explicit format instructions in the prompt, few-shot examples of correctly formatted output, and structured generation (constrained decoding) that guarantees schema compliance. Prompt-only formatting is probabilistic; constrained decoding is deterministic.

Common pitfalls: models adding markdown fences around JSON, truncating long structured output, or inventing fields not in the schema. Validate outputs programmatically and include repair prompts or retry logic for malformed responses.

## Key Concepts

- Explicit format instructions: JSON, XML, tables, lists
- Few-shot examples of correctly formatted output
- Structured generation for guaranteed schema compliance
- Prompt-only formatting is probabilistic, not guaranteed
- Watch for markdown fences wrapping JSON output
- Validate outputs programmatically with parsers
- Retry or repair prompts for malformed responses

