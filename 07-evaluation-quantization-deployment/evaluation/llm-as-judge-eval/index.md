---
title: LLM-as-judge
layout: default
---

# LLM-as-judge

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Evaluation](/07-evaluation-quantization-deployment/evaluation/) · **LLM-as-judge**

---

## Overview

LLM-as-judge evaluation uses a capable language model to score or compare model outputs, replacing expensive human evaluation for development iteration. GPT-4 as judge became standard after the MT-Bench paper demonstrated high correlation with human preferences.

Judge-based evaluation enables scalable comparison of fine-tuning checkpoints, alignment methods, and model variants. However, judges have known biases: position bias (preferring first response), verbosity bias (preferring longer answers), and self-preference (favoring own model family outputs).

Best practice: calibrate judge scores against human ratings, use pairwise comparison with position swapping, and combine LLM-judge with rule-based metrics.

## Key Concepts

- **GPT-4 judge** - standard judge model for MT-Bench and AlpacaEval
- **Pairwise comparison** - judge picks better of two responses for same prompt
- **Pointwise scoring** - judge assigns 1–10 score on rubric dimensions
- **Position bias mitigation** - evaluate both orderings and average results
- **Rubric design** - explicit criteria improve judge reliability and consistency
- **Human correlation** - validate judge scores against human ratings periodically
- **Cost** - judge API calls add evaluation cost; batch and cache where possible
- **Alternatives** - Prometheus, Prometheus 2, and fine-tuned judge models

## Subtopics

- [MT-Bench](./mt-bench/)
- [Chatbot Arena](./chatbot-arena/)

