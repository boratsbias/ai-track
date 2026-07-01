---
title: Prompt Sensitivity
layout: default
---

# Prompt Sensitivity

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Testing, Chaining & Self-Refinement](/22-prompt-engineering/prompt-testing-chaining-refinement/) · **Prompt Sensitivity**

---

## Overview

Prompt sensitivity refers to how much model output changes in response to small perturbations in the prompt-word choice, example order, punctuation, or whitespace. Highly sensitive prompts are fragile and unreliable in production.

Sensitivity varies by model, task, and prompt structure. Studies show that swapping synonymous words, reordering few-shot examples, or adding irrelevant sentences can flip classification results or change reasoning paths entirely.

Measuring sensitivity requires systematic testing: run prompt variants against an evaluation set and measure output variance. High variance signals a prompt that needs more explicit constraints, better examples, or structured output enforcement.

## Key Concepts

- Small prompt changes can produce large output shifts
- Sensitive to word choice, example order, punctuation
- Varies by model, task, and prompt structure
- High sensitivity = fragile, unreliable production prompt
- Measure with systematic variant testing
- Mitigate with explicit constraints and structured output
- Sensitivity analysis should be part of prompt QA

