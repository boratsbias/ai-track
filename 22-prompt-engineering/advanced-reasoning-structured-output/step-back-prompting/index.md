---
title: Step-Back Prompting
layout: default
---

# Step-Back Prompting

[Home](/) · [Module 22](/22-prompt-engineering/) · [Advanced Reasoning & Structured Output](/22-prompt-engineering/advanced-reasoning-structured-output/) · **Step-Back Prompting**

---

## Overview

Step-back prompting asks the model to first derive high-level principles or abstractions relevant to the problem, then apply those principles to the specific question. This reduces errors on questions that benefit from general domain knowledge before specifics.

The technique works in two phases: (1) "What are the key concepts/principles for solving this type of problem?" and (2) "Now apply those principles to solve [specific question]." This can be a single prompt or a chain of two calls.

Step-back is particularly effective for physics, economics, and legal reasoning where applying general principles correctly prevents category errors. It complements CoT by front-loading the right conceptual frame.

## Key Concepts

- Two-phase: derive principles, then apply to specifics
- Front-loads relevant domain abstractions
- Reduces category errors in complex domains
- Can be single-prompt or two-call chain
- Effective for physics, economics, legal reasoning
- Complements chain-of-thought prompting
- Principles phase acts as a reasoning scaffold

