---
title: Alpaca
layout: default
---

# Alpaca

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **Alpaca**

---

## Overview

The Alpaca model from Stanford CRFM fine-tuned LLaMA 7B on 52K instruction-following examples generated via Self-Instruct using OpenAI's text-davinci-003. Alpaca demonstrated that a small open model could achieve GPT-3.5-level instruction following at a fraction of the cost.

The Alpaca dataset became one of the most widely used open instruction-tuning corpora, spawning derivatives like Alpaca-GPT4 (same pipeline with GPT-4 as generator) and inspiring the open-source LLM fine-tuning ecosystem.

Alpaca's limitations-factual errors, shallow reasoning, and lack of safety training-motivated subsequent datasets with better filtering, stronger generators, and human review.

## Key Concepts

- **LLaMA 7B base** - Meta's open-weight model fine-tuned with Alpaca recipe
- **52K examples** - Self-Instruct generated from 175 human seed tasks
- **text-davinci-003** - OpenAI model used as generation teacher
- **Low cost** - ~$500 in API calls to generate full dataset
- **Open release** - model weights and dataset released for research use
- **Quality gaps** - factual errors, limited reasoning, no safety alignment
- **Alpaca-GPT4** - successor using GPT-4 generator for higher quality outputs
- **Ecosystem impact** - catalyzed open-source instruction tuning movement

