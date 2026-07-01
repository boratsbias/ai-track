---
title: Anatomy of a Prompt
layout: default
---

# Anatomy of a Prompt

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Anatomy & Basic Techniques](/22-prompt-engineering/prompt-anatomy-basic-techniques/) · **Anatomy of a Prompt**

---

## Overview

A prompt is the complete input instruction sent to a language model to elicit a desired response. Understanding its anatomy-system message, user message, examples, constraints, and output format-is the foundation of effective prompt engineering.

Modern chat models consume structured message lists, not a single string. Each message has a role (system, user, assistant) and content. The system message sets persistent behavior; user messages carry the task; assistant messages in few-shot examples demonstrate desired patterns.

Well-structured prompts separate concerns: who the model should be (role), what it should do (task), how it should reason (technique), and what format to output (schema). Mixing these reduces clarity and makes prompts harder to test and iterate.

## Key Concepts

- System message: persistent behavior and constraints
- User message: the specific task or question
- Assistant message: model output or few-shot examples
- Role assignment, task description, and output format as distinct layers
- Constraints: length, tone, language, and scope boundaries
- Delimiters and structure markers for complex inputs
- Separation of concerns improves testability and iteration

