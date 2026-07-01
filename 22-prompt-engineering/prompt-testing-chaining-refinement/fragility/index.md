---
title: Fragility
layout: default
---

# Fragility

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Testing, Chaining & Self-Refinement](/22-prompt-engineering/prompt-testing-chaining-refinement/) · **Fragility**

---

## Overview

Prompt fragility is the practical consequence of sensitivity: a prompt that works well in development but fails unpredictably in production due to edge-case inputs, model updates, or environmental differences. Fragile prompts are the leading cause of LLM application regressions.

Common fragility sources: overfitted few-shot examples, implicit assumptions about input format, reliance on model-specific behavior, and missing fallback instructions for ambiguous inputs. A prompt that scores 95% on a clean eval set may fail on real user inputs.

Anti-fragility strategies: broader evaluation sets, adversarial input testing, explicit handling of edge cases in the prompt, structured output, and versioning with regression tests. Treat prompts as software with CI/CD, not one-time creative writing.

## Key Concepts

- Works in dev, fails unpredictably in production
- Leading cause of LLM application regressions
- Sources: overfitted examples, implicit input assumptions
- Model updates can break previously working prompts
- Clean eval scores don't guarantee production robustness
- Mitigate with adversarial testing and edge-case handling
- Prompts need CI/CD and regression tests like code

