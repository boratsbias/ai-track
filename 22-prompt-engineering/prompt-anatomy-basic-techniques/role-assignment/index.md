---
title: Role Assignment
layout: default
---

# Role Assignment

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Anatomy & Basic Techniques](/22-prompt-engineering/prompt-anatomy-basic-techniques/) · **Role Assignment**

---

## Overview

Role assignment tells the model who it should be-a senior Python engineer, a medical triage assistant, a legal document reviewer. Roles prime the model to draw on relevant knowledge patterns and adopt appropriate tone, vocabulary, and caution levels.

Roles work best when specific: "senior backend engineer specializing in distributed systems" outperforms "helpful assistant." Include expertise level, domain, and any relevant constraints ("you never provide medical diagnoses").

Role assignment is typically placed in the system prompt for persistence. It can be combined with few-shot examples showing how that role would handle tasks. Avoid roles that encourage harmful behavior or overconfidence in high-stakes domains.

## Key Concepts

- Primes model with domain expertise and tone
- Specific roles outperform generic "helpful assistant"
- Include expertise level and domain constraints
- Typically placed in system prompt for persistence
- Combine with few-shot for role-consistent examples
- Set caution levels for high-stakes domains
- Avoid roles that encourage unsafe behavior

