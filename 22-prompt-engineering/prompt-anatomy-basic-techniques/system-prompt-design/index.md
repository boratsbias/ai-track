---
title: System Prompt Design
layout: default
---

# System Prompt Design

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Anatomy & Basic Techniques](/22-prompt-engineering/prompt-anatomy-basic-techniques/) · **System Prompt Design**

---

## Overview

The system prompt defines the agent's persistent identity, capabilities, constraints, and behavioral rules across an entire conversation. Unlike per-turn user messages, the system prompt sets the foundation the model references on every call.

Effective system prompts are specific but not bloated. They cover: role and expertise, allowed/disallowed actions, output format defaults, safety boundaries, and tool-use instructions. Overly long system prompts waste context and can confuse the model with conflicting rules.

System prompts should be versioned and tested like code. Small wording changes can shift behavior significantly. Treat the system prompt as configuration, not documentation-every sentence should influence model behavior.

## Key Concepts

- Persistent identity and behavior across all turns
- Defines role, expertise, and capability boundaries
- Specifies default output format and safety rules
- Tool-use instructions and action constraints
- Concise and specific-avoid documentation bloat
- Version-controlled and regression-tested
- Small wording changes can significantly shift behavior

