---
title: FLAN
layout: default
---

# FLAN

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **FLAN**

---

## Overview

FLAN (Finetuned Language Net) pioneered large-scale instruction tuning by fine-tuning T5 on 1.8K tasks phrased as instructions across 473 task clusters. FLAN demonstrated that multi-task instruction tuning enables zero-shot generalization to held-out tasks.

FLAN's task collection spans NLP benchmarks reformulated as natural language instructions: sentiment analysis becomes 'Is this review positive or negative?', summarization becomes 'Summarize the following article:'. This unification lets one model handle many task types through a single interface.

FLAN-T5 and FLAN-PaLM showed scaling instruction tuning data and model size improves zero-shot performance. FLAN v2 expanded to chain-of-thought prompting and few-shot exemplars within instructions.

## Key Concepts

- **1.8K tasks** - reformulated NLP benchmarks as natural language instructions
- **473 clusters** - task groupings with held-out clusters for zero-shot evaluation
- **T5 base** - encoder-decoder architecture; FLAN-T5 widely used in research
- **Zero-shot eval** - test on task clusters never seen during training
- **Instruction phrasing** - multiple templates per task improve robustness
- **FLAN v2** - added chain-of-thought and few-shot examples in instructions
- **Scaling insight** - more tasks + larger model = better zero-shot generalization
- **Legacy impact** - established instruction tuning as standard post-training step

