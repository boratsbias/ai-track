---
title: TRL SFT Trainer
layout: default
---

# TRL SFT Trainer

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **TRL SFT Trainer**

---

## Overview

SFTTrainer in TRL handles supervised fine-tuning with automatic chat template application, completion-only loss masking, and integration with PEFT LoRA adapters. It extends Hugging Face Trainer with LLM-specific data collation and formatting.

Configure SFTTrainer with a dataset (Hub or local), model, tokenizer, and SFTConfig specifying max sequence length, packing, and training hyperparameters. Pass a PeftConfig for LoRA/QLoRA training without modifying the base model loading code.

SFTTrainer supports sequence packing (combining multiple examples in one sequence) for improved GPU utilization when examples are shorter than max sequence length.

## Key Concepts

- **SFTConfig** - max_seq_length, packing, dataset_text_field configuration
- **Chat template** - automatic application via tokenizer.apply_chat_template()
- **Completion-only loss** - DataCollatorForCompletionOnlyLM masks prompt tokens
- **PEFT integration** - pass PeftConfig for LoRA; SFTTrainer handles adapter setup
- **Sequence packing** - combine short examples into full-length sequences
- **Dataset formats** - Hub datasets, local JSON/JSONL, conversational dict format
- **Training args** - standard HF TrainingArguments for LR, batch size, epochs
- **Example** - ~20 lines of code for complete SFT pipeline with LoRA

