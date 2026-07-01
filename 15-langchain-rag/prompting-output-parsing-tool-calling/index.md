---
title: Prompting, Output Parsing & Tool Calling
layout: default
---

# Prompting, Output Parsing & Tool Calling

[Home](/) · [Module 15](/15-langchain-rag/) · [Prompting, Output Parsing & Tool Calling](/15-langchain-rag/prompting-output-parsing-tool-calling/)

---

## Overview

LangChain provides structured abstractions for the three core LLM interaction patterns: prompt templating, output parsing into typed objects, and tool/function calling for agent actions.

These building blocks appear in virtually every LangChain application and agent pipeline.

## Key Concepts

- Design prompt templates with variables, few-shot examples, and system messages
- Parse LLM outputs into Pydantic models with output parsers and structured generation
- Implement tool calling and function calling for agent action selection
- Handle parsing failures with retry logic and fallback strategies
- Combine prompting, parsing, and tool calling in unified LCEL chains
- Test prompt templates and parsers against edge cases and malformed outputs

## Topics

- [Prompt Engineering](./prompt-engineering-langchain/)
- [Structured Output & Output Parsers](./structured-output-parsers/)
- [Tool Calling & Function Calling](./tool-calling-function-calling/)
