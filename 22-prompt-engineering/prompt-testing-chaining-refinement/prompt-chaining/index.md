---
title: Prompt Chaining
layout: default
---

# Prompt Chaining

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Testing, Chaining & Self-Refinement](/22-prompt-engineering/prompt-testing-chaining-refinement/) · **Prompt Chaining**

---

## Overview

Prompt chaining decomposes a complex task into a sequence of simpler prompts, where each step's output feeds the next step's input. This improves reliability by giving each call a focused, achievable subtask instead of one overloaded prompt.

Common chains: extract → transform → format; research → outline → draft → edit; classify → route → specialized handler. Each link in the chain can use a different model, temperature, or system prompt optimized for that subtask.

Chaining trade-offs: increased latency and cost (multiple API calls), but often higher quality and easier debugging. Failed steps can be retried independently. LangChain, LangGraph, and custom orchestrators implement chaining patterns.

## Key Concepts

- Complex task split into sequential simpler prompts
- Each step's output feeds the next step's input
- Patterns: extract→transform→format, draft→edit
- Per-step model, temperature, and prompt optimization
- Higher latency and cost, but better reliability
- Failed steps retried independently
- Implemented via LangChain, LangGraph, or custom code

