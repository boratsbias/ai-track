---
title: "Alpaca: Scaling Self-Instruct"
layout: default
---

# Alpaca: Scaling Self-Instruct

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **Alpaca: Scaling Self-Instruct**

---

## Overview

The Alpaca dataset demonstrated that Self-Instruct could scale to 52K examples using OpenAI's `text-davinci-003` as the generator, fine-tuning LLaMA 7B to match much larger models on instruction-following benchmarks. This result catalyzed open-source instruction tuning and established synthetic data as a viable path to capable chat models.

Alpaca's pipeline followed Self-Instruct closely: generate instructions from 175 seed tasks, classify task types, generate instances, and filter with heuristics. The key insight was that data scale and diversity mattered more than model scale for instruction following.

Subsequent work (Alpaca-GPT4, OpenHermes, etc.) improved on Alpaca by using stronger generators, better filtering, and human review. Alpaca remains a reference point for minimum viable synthetic SFT datasets.

## Key Concepts

- **52K examples** - generated from 175 human seed tasks via Self-Instruct
- **text-davinci-003** - OpenAI model used as the generation teacher
- **LLaMA 7B target** - fine-tuned model rivaled GPT-3.5 on instruction benchmarks
- **Open release** - dataset and recipe spurred open-source instruction tuning
- **Heuristic filtering** - ROUGE-L dedup, length limits, keyword filters
- **Limitations** - factual errors, shallow reasoning, generator bias
- **Successors** - Alpaca-GPT4, Dolly, OpenHermes improved quality and scale
- **Lesson** - synthetic scale + open base model democratizes instruction tuning

