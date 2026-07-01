---
title: Meta-Prompting
layout: default
---

# Meta-Prompting

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Testing, Chaining & Self-Refinement](/22-prompt-engineering/prompt-testing-chaining-refinement/) · **Meta-Prompting**

---

## Overview

Meta-prompting uses an LLM to generate, critique, or optimize prompts rather than solving the task directly. A meta-prompt might ask the model to write a better system prompt, suggest few-shot examples, or critique a draft prompt's weaknesses.

Applications include: automatic prompt optimization (APO), prompt generation from task descriptions, and iterative prompt refinement loops. Meta-prompting treats prompt engineering itself as a task the model can assist with.

Risks: the model may generate verbose, overfitted, or subtly harmful prompts. Always validate meta-generated prompts with evaluation suites before deploying. Human review remains important for high-stakes applications.

## Key Concepts

- LLM generates, critiques, or optimizes prompts
- Applications: APO, prompt generation, refinement loops
- Treats prompt engineering as a model-assistable task
- Can discover effective phrasings humans miss
- Risk: verbose, overfitted, or harmful generated prompts
- Always validate with evaluation suites before deploying
- Human review essential for high-stakes applications

