---
title: Fine-Tuning SLMs
layout: default
---

# Fine-Tuning SLMs

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Small Language Models](/10-small-language-models-distillation/small-language-models/) · **Fine-Tuning SLMs**

---

## Overview

Fine-tuning is the most common path to a production-ready SLM: start from a pre-trained small base (Llama 3.2 1B, Phi-3 mini, Gemma 2B) and adapt it to specific tasks via supervised fine-tuning (SFT), preference optimization (DPO/RLHF), or continued pre-training on domain corpora.

SLMs fine-tune faster and cheaper than LLMs-full fine-tunes fit on single GPUs, and LoRA/QLoRA adapters reduce memory further. This enables rapid iteration: train, evaluate, adjust data, repeat within hours. Parameter-efficient methods often match full fine-tune quality on narrow tasks.

Data requirements are modest but quality-sensitive: hundreds to tens of thousands of high-quality examples often suffice for task-specific SLMs, compared to millions needed for general LLM alignment. Overfitting is a real risk at small scale; holdout evaluation and early stopping are essential.

Fine-tuning SLMs also pairs naturally with distillation-using a large teacher to generate training responses before SFT on the student-combining teacher capability with student efficiency in a practical two-stage pipeline.

## Key Concepts

- **Base model selection**: Choose an open-weight SLM aligned with licensing, language, and domain needs.
- **SFT for task adaptation**: Instruction-response pairs teach format and domain behavior.
- **LoRA/QLoRA**: Low-rank adapters enable fine-tuning on consumer GPUs with minimal weight updates.
- **Overfitting risk**: Small models memorize limited datasets quickly; validation sets are mandatory.
- **DPO/RLHF alignment**: Preference optimization improves response quality beyond SFT alone.
- **Continued pre-training**: Domain corpus training before SFT builds specialized vocabulary and knowledge.
- **Teacher-generated data**: LLM outputs bootstrap fine-tuning datasets cheaply at scale.
- **Evaluation loops**: Task-specific metrics on production-like inputs validate each fine-tune iteration.

