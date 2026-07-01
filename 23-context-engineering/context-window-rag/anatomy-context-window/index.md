---
title: Anatomy of a Context Window
layout: default
---

# Anatomy of a Context Window

[Home](/) · [Module 23](/23-context-engineering/) · [Context Window Anatomy & RAG as Context Construction](/23-context-engineering/context-window-rag/) · **Anatomy of a Context Window**

---

## Overview

The context window is the maximum number of tokens a model can process in a single request-including system prompt, conversation history, retrieved documents, tool results, and the current user message. It is the fundamental resource constraint in context engineering.

Context is not just a size limit-it has quality dimensions. Models exhibit "lost in the middle" effects where information in the center of long contexts is recalled less reliably than content at the beginning or end. Attention is finite even within the window.

Effective context engineering treats the window as scarce, valuable real estate. Every token should earn its place: irrelevant history, redundant tool outputs, and verbose system prompts all compete with the information needed for the current task.

## Key Concepts

- Maximum tokens per request: system + history + retrieval + input
- Finite resource-every token competes for attention
- "Lost in the middle" effect in long contexts
- Beginning and end positions recalled more reliably
- Context quality matters as much as context quantity
- System prompt, examples, and tools consume window space
- Foundation for all context engineering decisions

