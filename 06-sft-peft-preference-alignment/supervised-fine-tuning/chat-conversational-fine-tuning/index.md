---
title: Chat / conversational fine-tuning
layout: default
---

# Chat / conversational fine-tuning

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **Chat / conversational fine-tuning**

---

## Overview

Chat and conversational fine-tuning trains models on multi-turn dialogue data rather than single-turn instruction pairs. The model learns to maintain context across turns, ask clarifying questions, and produce coherent multi-step responses.

Chat SFT datasets include ShareGPT conversations, LMSYS chat logs, and synthetic multi-turn dialogues. Training uses chat templates with loss masking on all assistant turns (or just the final turn, depending on configuration).

This stage is critical for production chatbots and assistants where users expect natural conversation flow, not isolated question-answer exchanges.

## Key Concepts

- **Multi-turn data** - conversations with 2–20+ turns between user and assistant
- **Context tracking** - model learns to reference prior turns in responses
- **ShareGPT format** - community conversation dataset with human-AI dialogues
- **Loss on all turns** - compute loss on every assistant message in conversation
- **System prompt training** - include system messages to teach persona and constraints
- **Clarification behavior** - models learn to ask follow-up questions when needed
- **Truncation handling** - long conversations truncated from oldest turns
- **Evaluation** - MT-Bench multi-turn questions test conversational ability

