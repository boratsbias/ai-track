---
title: Preference Dataset Generation
layout: default
---

# Preference Dataset Generation

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **Preference Dataset Generation**

---

## Overview

Preference datasets contain triplets of (prompt, chosen response, rejected response) used for alignment methods like DPO, ORPO, and RLHF. Synthetic preference generation uses LLMs to produce multiple candidate responses, then selects or ranks them to form preference pairs.

Common approaches include: generating diverse responses at different temperatures, using a stronger model's output as chosen and a weaker model's as rejected, and employing LLM-as-judge to rank candidates. Human annotation remains the gold standard but synthetic methods scale preference data for initial alignment iterations.

Preference data quality directly affects alignment outcomes. Noisy or incorrectly labeled pairs teach the model wrong preferences and can cause reward hacking or capability regression.

## Key Concepts

- **Triplet schema** - prompt, chosen (preferred), rejected (dispreferred) responses
- **Multi-sample generation** - diverse candidates via temperature and model variation
- **LLM-as-judge ranking** - stronger model selects best and worst from candidates
- **Teacher-student pairs** - GPT-4 output as chosen, smaller model as rejected
- **Constitutional AI** - model critiques and revises its own outputs for preference labels
- **Pairwise vs pointwise** - pairwise comparisons are more reliable for human annotators
- **Margin filtering** - discard pairs where chosen/rejected are too similar
- **Use cases** - DPO, IPO, ORPO, reward model training, RLHF PPO

