---
title: Self-Instruct
layout: default
---

# Self-Instruct

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **Self-Instruct**

---

## Overview

Self-Instruct is a bootstrapping method that uses a seed set of human-written instruction examples to generate new instructions and responses from an LLM. The model first generates diverse task instructions, filters them for quality and deduplication, then generates inputs (if applicable) and outputs for each accepted instruction.

This approach dramatically reduces human annotation cost while producing datasets with broader task coverage than manual curation alone. The original Self-Instruct paper used 175 seed tasks to generate 52K examples for fine-tuning GPT-3-class models.

Quality depends heavily on seed diversity and filtering heuristics. Without robust dedup and quality checks, self-instruct pipelines produce repetitive, shallow examples that inflate dataset size without improving model capability.

## Key Concepts

- **Seed tasks** - small human-written set defining initial task distribution
- **Instruction generation** - LLM proposes new tasks conditioned on seed examples
- **Classification step** - categorize new instructions (QA, classification, generation, etc.)
- **Instance generation** - create input/output pairs for each accepted instruction
- **Filtering** - ROUGE-L overlap, length checks, and keyword blocklists
- **Deduplication** - embedding or n-gram similarity to remove near-duplicates
- **Scaling** - iterate generation rounds to expand coverage
- **Limitations** - inherits teacher model biases and capability ceiling

