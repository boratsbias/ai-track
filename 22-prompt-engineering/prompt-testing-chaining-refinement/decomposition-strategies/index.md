---
title: Decomposition Strategies
layout: default
---

# Decomposition Strategies

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Testing, Chaining & Self-Refinement](/22-prompt-engineering/prompt-testing-chaining-refinement/) · **Decomposition Strategies**

---

## Overview

Decomposition strategies break a problem into subproblems before solving. Unlike simple chaining, decomposition involves a planning step that identifies what subtasks exist and in what order-or parallel-they should be executed.

Strategies include: least-to-most (solve simple subproblems first, build up), divide-and-conquer (independent subproblems merged at the end), and plan-and-execute (generate a full plan, then execute each step). The choice depends on task dependencies.

Decomposition is essential for tasks exceeding single-call context or reasoning limits. A 50-page document analysis, multi-file code refactor, or research report all benefit from explicit decomposition before execution.

## Key Concepts

- Planning step identifies subtasks and execution order
- Least-to-most: simple subproblems first, build up
- Divide-and-conquer: independent subproblems, merge results
- Plan-and-execute: full plan then sequential execution
- Choice depends on subtask dependencies
- Essential for tasks exceeding single-call limits
- Combines with chaining for execution

