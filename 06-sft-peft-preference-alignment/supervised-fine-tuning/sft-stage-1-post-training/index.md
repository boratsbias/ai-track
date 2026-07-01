---
title: SFT as Stage 1 of every post-training pipeline
layout: default
---

# SFT as Stage 1 of every post-training pipeline

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **SFT as Stage 1 of every post-training pipeline**

---

## Overview

Supervised fine-tuning (SFT) is the first stage of post-training for modern LLMs, following pre-training. It teaches the base model to follow instructions, maintain conversational format, and perform useful tasks using curated (instruction, response) or chat datasets.

SFT transforms a base completion model into an instruction-following assistant. The model learns to recognize instruction patterns, adopt helpful and harmless response styles, and format outputs appropriately. Quality and diversity of the SFT dataset directly determine the model's baseline capabilities before alignment.

After SFT, models typically undergo preference alignment (DPO, RLHF) to improve response quality, safety, and user preference-but SFT establishes the foundation.

## Key Concepts

- **Post-training stage 1** - SFT follows pre-training, precedes alignment
- **Instruction following** - teaches model to respond to user requests helpfully
- **Chat format** - model learns conversational turn structure and role behavior
- **Dataset quality** - curated examples define capability ceiling for later stages
- **Loss masking** - train only on assistant response tokens
- **Typical duration** - 1–3 epochs over 10K–500K examples depending on domain
- **Evaluation** - instruction-following benchmarks (MT-Bench, AlpacaEval) after SFT
- **Next stage** - preference alignment (DPO/RLHF) builds on SFT checkpoint

