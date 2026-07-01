---
title: Self-Refinement Loops
layout: default
---

# Self-Refinement Loops

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Testing, Chaining & Self-Refinement](/22-prompt-engineering/prompt-testing-chaining-refinement/) · **Self-Refinement Loops**

---

## Overview

Self-refinement loops have the model critique and improve its own output over multiple iterations. The typical pattern: generate → self-critique → revise → (repeat until quality threshold or max iterations). This mimics human draft-and-edit workflows.

Self-refinement improves quality on writing, code generation, and complex reasoning tasks without human intervention. The critique prompt must be specific about what to evaluate (accuracy, completeness, format, safety) to avoid generic non-improvements.

Trade-offs: each iteration doubles (or more) token cost and latency. Set max iteration limits and quality gates to prevent infinite loops. Compare against single-call with chain-of-thought to ensure refinement actually adds value.

## Key Concepts

- Generate → critique → revise iterative loop
- Mimics human draft-and-edit workflow
- Improves writing, code, and complex reasoning
- Critique prompt must specify evaluation criteria
- Token cost and latency multiply per iteration
- Set max iterations and quality gate thresholds
- Compare against single-call CoT to validate value

