---
title: Instruction tuning
layout: default
---

# Instruction tuning

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **Instruction tuning**

---

## Overview

Instruction tuning fine-tunes a pre-trained LLM on a large collection of (instruction, output) pairs covering diverse tasks. Unlike task-specific fine-tuning, instruction tuning uses multi-task data so the model generalizes to unseen instructions at inference time-a capability called zero-shot task generalization.

Key datasets include FLAN (1.8K tasks), Alpaca (52K Self-Instruct examples), and OpenHermes (900K+ curated examples). The field has evolved from simple prompt-response pairs to complex multi-turn conversations with tool use.

Instruction tuning is the standard first step in converting base models into helpful assistants and remains essential even as base models improve.

## Key Concepts

- **Multi-task training** - diverse instructions teach general task-following ability
- **Zero-shot generalization** - model handles unseen instruction phrasings at inference
- **FLAN** - Google's 1.8K task collection; established instruction tuning methodology
- **Alpaca** - 52K Self-Instruct examples; democratized open-source instruction tuning
- **OpenHermes** - large curated mixture of high-quality instruction datasets
- **Prompt diversity** - paraphrase and augment instructions to improve robustness
- **Task format** - classification, QA, generation, reasoning in unified instruction format
- **Scaling law** - more diverse instructions generally improve generalization up to a point

## Subtopics

- [FLAN](./flan/)
- [Alpaca](./alpaca/)
- [OpenHermes](./openhermes/)

