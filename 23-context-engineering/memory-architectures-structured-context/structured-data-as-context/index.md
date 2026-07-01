---
title: Structured Data as Context
layout: default
---

# Structured Data as Context

[Home](/) · [Module 23](/23-context-engineering/) · [Memory Architectures & Structured Context](/23-context-engineering/memory-architectures-structured-context/) · **Structured Data as Context**

---

## Overview

Structured data-JSON, XML, database rows, API schemas-can be injected directly into the context window as grounding material. Unlike unstructured text, structured data enables precise field-level reasoning and reduces ambiguity.

Best practices: use clear delimiters, include schema descriptions, limit row counts, and highlight key fields. For large datasets, provide aggregates and samples rather than full dumps. The model reasons better over 10 representative rows than 10,000.

Structured context pairs well with structured output: ask the model to reason over JSON input and produce JSON output. This creates reliable machine-to-machine pipelines where parsing is deterministic on both sides.

## Key Concepts

- JSON, XML, tables as grounding context
- Enables precise field-level reasoning
- Use delimiters, schema descriptions, and key field highlights
- Limit row counts-samples over full datasets
- Aggregates and summaries for large data
- Pairs with structured output for reliable pipelines
- Reduces ambiguity vs. unstructured text context

