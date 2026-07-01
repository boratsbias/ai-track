---
title: What pre-training produces (base model)
layout: default
---

# What pre-training produces (base model)

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/) · **What pre-training produces (base model)**

---

## Overview

Pre-training produces a **base model** (also called a pretrained or foundation model)-a neural network that has learned statistical patterns of language by predicting tokens across trillions of text tokens. This model encodes broad world knowledge, grammar, reasoning patterns, and domain-specific information present in its training data, all compressed into its weight parameters.

A base model is fundamentally a **next-token predictor**. Given any text prefix, it generates the most likely continuation. It does not distinguish between a user instruction and a document to complete-it simply continues text. Ask a base model "What is the capital of France?" and it might continue with more questions, start a Wikipedia article, or generate random text, because it has never learned the instruction-following format.

The quality of a base model depends on training data composition, model architecture, compute budget, and training duration. Base models from different labs (LLaMA, Mistral, Qwen) differ in knowledge coverage, reasoning ability, and language support based on these factors.

## Key Concepts

- **Next-token prediction** - Core capability: given a prefix, predict the most probable next token
- **Compressed knowledge** - World facts, code patterns, and language structures encoded in model weights
- **No instruction awareness** - Base models treat all input as text to continue, not as commands to follow
- **Autoregressive generation** - Produces output token-by-token; quality depends on prompt framing
- **Checkpoint format** - Saved as weight files (safetensors, bin) plus config and tokenizer
- **Evaluation via perplexity** - Base model quality measured by how well it predicts held-out text
- **Foundation for fine-tuning** - Base models are the starting point for all downstream adaptation
- **Open-weight availability** - Meta (LLaMA), Mistral, Qwen release base models for community fine-tuning

