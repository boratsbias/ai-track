---
title: Instruction pairs
layout: default
---

# Instruction pairs

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **Instruction pairs**

---

## Overview

Instruction-pair datasets encode a single user request and a reference assistant response. This format powered early instruction-tuning work (Alpaca, FLAN) and remains the simplest path to domain adaptation when conversations are single-turn.

Each row typically contains an instruction (what to do), an optional input (context such as a passage or code snippet), and an output (the target completion). During training, the instruction and input are concatenated into the prompt; only the output tokens receive gradient updates when loss masking is applied correctly.

Instruction pairs scale well with synthetic generation pipelines because each example is independent. The main limitation is that they cannot represent multi-turn dialogue, system prompts, or tool-call turns without extending the schema.

## Key Concepts

- **Core fields** - instruction, optional input, and required output
- **Prompt construction** - templates combine fields into a single user message
- **Loss masking** - compute loss only on output tokens, not the prompt
- **Alpaca template** - `### Instruction:` / `### Input:` / `### Response:` delimiter pattern
- **Quality signals** - length, perplexity, and LLM-judge scores for filtering
- **Augmentation** - paraphrase instructions to improve generalization
- **Negative examples** - optional rejected outputs for preference learning
- **Batching** - pad to max length within batch; truncate long inputs

