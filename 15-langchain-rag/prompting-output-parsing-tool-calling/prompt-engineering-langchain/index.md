---
title: Prompt Engineering
layout: default
---

# Prompt Engineering

[Home](/) · [Module 15](/15-langchain-rag/) · [Prompting, Output Parsing & Tool Calling](/15-langchain-rag/prompting-output-parsing-tool-calling/) · **Prompt Engineering**

---

## Overview

Prompt engineering in LangChain goes beyond writing static text strings. LangChain provides structured prompt templates, few-shot example selectors, message-based prompt composition, and dynamic variable injection-tools that make prompts maintainable, testable, and reusable across chains and models.

`ChatPromptTemplate` is the primary abstraction for chat models, accepting a list of message templates (system, human, AI) with `{variable}` placeholders. Templates are composed programmatically: add a system message, inject few-shot examples, append the user's question. `PromptTemplate` serves the same role for completion-style models. Both support partial variables bound at chain construction time.

Few-shot prompting is managed through example selectors: `SemanticSimilarityExampleSelector` retrieves the most relevant examples from a pool based on the current query, while `LengthBasedExampleSelector` adjusts example count based on available context window. This dynamic example selection outperforms static few-shot sets on diverse query types.

For RAG, prompt engineering focuses on context injection: formatting retrieved documents into the prompt without exceeding context limits, instructing the model to ground answers in provided context, and handling cases where retrieved context is insufficient. LangChain's `create_stuff_documents_chain` and `create_retrieval_chain` encapsulate these patterns.

## Key Concepts

- **ChatPromptTemplate**: Multi-message prompt with role templates (system, human, AI) and variable placeholders
- **PromptTemplate**: Single-string template for completion models with `{variable}` substitution
- **Few-shot example selectors**: Dynamically choose relevant examples based on query similarity or context budget
- **Partial variables**: Bind some template variables at construction; remaining filled at invoke time
- **Message placeholders**: `MessagesPlaceholder` inserts conversation history dynamically into chat prompts
- **RAG prompt patterns**: System instruction + context documents + user question; "answer based on context only"
- **create_stuff_documents_chain**: Standard chain stuffing all retrieved docs into a single prompt
- **Prompt versioning**: Store prompt templates externally for A/B testing and iteration without code changes

