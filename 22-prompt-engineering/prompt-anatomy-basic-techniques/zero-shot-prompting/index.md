---
title: Zero-Shot Prompting
layout: default
---

# Zero-Shot Prompting

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Anatomy & Basic Techniques](/22-prompt-engineering/prompt-anatomy-basic-techniques/) · **Zero-Shot Prompting**

---

## Overview

Zero-shot prompting asks the model to perform a task without providing any examples-relying entirely on instructions and the model's pre-trained knowledge. It is the simplest prompting technique and often sufficient for straightforward tasks with capable models.

Effective zero-shot prompts are explicit about the task, desired output format, and any constraints. Vague instructions like "summarize this" produce vague results; "Summarize in 3 bullet points, focusing on financial impact" produces structured, useful output.

Zero-shot works best when the task aligns with patterns the model saw during training. For niche domains, ambiguous tasks, or strict formatting requirements, one-shot or few-shot prompting typically outperforms zero-shot.

## Key Concepts

- No examples provided-instructions only
- Relies on model's pre-trained knowledge and instruction following
- Simplest and lowest-token prompting technique
- Requires explicit task description and output format
- Best for straightforward, well-known task types
- Performance degrades for niche domains or strict formats
- Baseline technique before trying few-shot or CoT

