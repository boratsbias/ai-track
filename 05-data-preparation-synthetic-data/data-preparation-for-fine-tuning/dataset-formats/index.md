---
title: Dataset formats
layout: default
---

# Dataset formats

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **Dataset formats**

---

## Overview

Choosing the right dataset format is one of the first decisions in any fine-tuning pipeline. Instruction pairs, chat transcripts, and completion-only formats each imply different loss computation, tokenization behavior, and evaluation protocols. A mismatch between how data is stored and how the training framework expects it is a common source of silent quality regressions.

Modern frameworks like Hugging Face TRL, Axolotl, and LLaMA-Factory accept JSON, JSONL, Parquet, and Hugging Face Dataset objects, but they normalize everything into token sequences through chat templates before training. Understanding the raw schema versus the rendered sequence helps you debug formatting bugs and design cleaner data pipelines.

The format you choose also constrains downstream tasks: instruction pairs suit single-turn QA, while multi-turn chat formats are required for conversational agents and tool-use fine-tuning. Invest time upfront in a consistent schema so scaling, filtering, and synthetic generation pipelines compose cleanly.

## Key Concepts

- **Instruction pairs** - `{instruction, input, output}` or `{prompt, response}` schemas for single-turn SFT
- **Chat format** - lists of `{role, content}` messages representing multi-turn conversations
- **ShareGPT vs Alpaca** - two widely used community conventions with different field names
- **Schema validation** - enforce required fields and type constraints before training
- **Column mapping** - tell training scripts which fields map to prompt vs completion
- **Multimodal extensions** - image/audio fields appended alongside text messages
- **Preference triplets** - `{prompt, chosen, rejected}` for DPO/RLHF datasets
- **Serialization** - JSONL for streaming; Parquet for large-scale columnar storage

## Subtopics

- [Instruction pairs](./instruction-pairs/)
- [Chat format](./chat-format/)

