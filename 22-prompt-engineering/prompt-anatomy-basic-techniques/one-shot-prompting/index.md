---
title: One-Shot Prompting
layout: default
---

# One-Shot Prompting

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Anatomy & Basic Techniques](/22-prompt-engineering/prompt-anatomy-basic-techniques/) · **One-Shot Prompting**

---

## Overview

One-shot prompting provides exactly one input-output example before the actual task. The example demonstrates the desired pattern-format, tone, reasoning style, or domain-specific handling-giving the model a concrete template to follow.

One-shot is a sweet spot between zero-shot simplicity and few-shot token cost. A single well-chosen example often dramatically improves output consistency, especially for formatting, classification labels, or domain-specific terminology.

The example must be representative and correct. A misleading or edge-case example can steer the model wrong. Place the example immediately before the real task, separated by clear delimiters.

## Key Concepts

- Single input-output example before the task
- Demonstrates format, tone, or reasoning pattern
- Lower token cost than few-shot prompting
- Often sufficient for format consistency tasks
- Example quality directly impacts output quality
- Use clear delimiters between example and task
- Step up from zero-shot when format matters

