---
title: "Structured Output & Output Parsers"
layout: default
---

# Structured Output & Output Parsers

[Home](/) · [Module 15](/15-langchain-rag/) · [Prompting, Output Parsing & Tool Calling](/15-langchain-rag/prompting-output-parsing-tool-calling/) · **Structured Output & Output Parsers**

---

## Overview

LLM outputs are inherently unstructured text, but most applications require typed data: JSON objects, Pydantic models, lists, or specific formats. LangChain's output parsers bridge this gap by instructing the model to produce structured output and then validating and parsing the response into typed Python objects.

Traditional parsers include `StrOutputParser` (raw text), `JsonOutputParser` (JSON with format instructions injected into prompt), and `PydanticOutputParser` (validates against a Pydantic model schema). These parsers append formatting instructions to the prompt and parse the LLM's text response, which works but is fragile-models may produce invalid JSON or deviate from the schema.

Modern approaches use the model's native structured output capabilities. `.with_structured_output(PydanticModel)` leverages tool calling or JSON mode to guarantee schema-compliant responses. This is more reliable than prompt-based parsing because the model's decoding is constrained to valid output structures. LangChain supports this pattern across OpenAI, Anthropic, and other providers.

Output parsers integrate seamlessly into LCEL chains: `chain = prompt | model | parser`. When streaming, parsers can use `PydanticOutputParser` with partial parsing to yield incrementally validated objects. For RAG, structured output enables extracting citations, confidence scores, and follow-up questions alongside the generated answer.

## Key Concepts

- **StrOutputParser**: Returns raw LLM text content; simplest parser for free-form responses
- **JsonOutputParser**: Injects JSON format instructions into prompt; parses response with json.loads
- **PydanticOutputParser**: Validates LLM output against a Pydantic model; auto-generates format instructions
- **with_structured_output()**: Uses model-native JSON mode or tool calling for guaranteed schema compliance
- **OutputFixingParser**: Wraps another parser; on failure, sends error + original output to LLM for correction
- **LCEL integration**: Parsers are Runnable; compose as final step: `prompt | model | parser`
- **Partial parsing**: Stream and incrementally validate structured output as tokens arrive
- **RAG structured output**: Extract answer + source citations + confidence in a single typed response

