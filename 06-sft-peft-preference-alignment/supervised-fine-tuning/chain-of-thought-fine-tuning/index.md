---
title: Chain-of-Thought fine-tuning
layout: default
---

# Chain-of-Thought fine-tuning

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **Chain-of-Thought fine-tuning**

---

## Overview

Chain-of-thought (CoT) fine-tuning teaches models to produce step-by-step reasoning before giving a final answer. Training examples include explicit reasoning traces ("Let's think step by step...") followed by the conclusion, improving performance on math, logic, and multi-hop reasoning tasks.

CoT fine-tuning can use human-written reasoning traces, GPT-4 generated explanations, or synthetic CoT from stronger models. The model learns both the reasoning format and the underlying reasoning patterns for specific task types.

CoT fine-tuning complements base model capabilities: even models with strong reasoning from pre-training benefit from explicit step-by-step training format.

## Key Concepts

- **Reasoning traces** - step-by-step explanations preceding final answers
- **Training format** - question + CoT reasoning + answer in output
- **Synthetic CoT** - generate reasoning traces with GPT-4 or o1-class models
- **Math and logic** - largest gains on tasks requiring multi-step computation
- **Trigger phrases** - 'Let's think step by step' activates reasoning mode
- **FLAN-CoT** - FLAN v2 included CoT exemplars in instruction templates
- **Quality of traces** - incorrect reasoning traces teach wrong patterns
- **Evaluation** - GSM8K, MATH, and BBH benchmarks measure CoT improvement

