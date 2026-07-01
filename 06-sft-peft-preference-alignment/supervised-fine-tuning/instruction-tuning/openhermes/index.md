---
title: OpenHermes
layout: default
---

# OpenHermes

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **OpenHermes**

---

## Overview

OpenHermes is a large-scale, curated instruction-tuning dataset aggregating and filtering multiple high-quality sources including GPT-4 generated data, human-written examples, and cleaned subsets of community datasets. Version 2.5 contains 900K+ examples across diverse task types.

OpenHermes emphasizes quality over raw scale: examples are deduplicated, filtered for coherence and correctness, and formatted consistently in ChatML. Models fine-tuned on OpenHermes consistently rank highly on open-source leaderboards.

The dataset is maintained by Nous Research and updated regularly, making it a practical default choice for open-source instruction tuning experiments.

## Key Concepts

- **900K+ examples** - aggregated from GPT-4, Claude, and curated community sources
- **Quality curation** - deduplication, filtering, and format normalization
- **ChatML format** - consistent message structure across all examples
- **Nous Research** - maintained and updated by Nous Research team
- **Task diversity** - coding, reasoning, creative writing, roleplay, math, and more
- **Leaderboard performance** - Hermes models rank highly on open LLM benchmarks
- **Versioning** - v2.5 latest; check release notes for composition changes
- **Usage** - popular default for fine-tuning Llama, Mistral, and Qwen models

