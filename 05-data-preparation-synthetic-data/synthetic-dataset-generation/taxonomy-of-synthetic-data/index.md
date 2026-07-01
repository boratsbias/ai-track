---
title: The Taxonomy of Synthetic Data
layout: default
---

# The Taxonomy of Synthetic Data

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **The Taxonomy of Synthetic Data**

---

## Overview

Synthetic training data spans several categories, each serving different fine-tuning objectives. Instruction data teaches task following; preference pairs enable alignment; distillation data transfers knowledge from teacher models; and augmentation data expands coverage of existing examples.

Understanding this taxonomy helps you select the right generation strategy. Self-instruct produces diverse instructions; evol-instruct increases complexity; LLM-as-judge creates preference labels; and RAG-grounded generation ensures factual grounding in domain documents.

Mixing synthetic categories without tracking provenance makes debugging and iteration difficult. Tag each example with its generation method and source model for reproducibility.

## Key Concepts

- **Instruction synthesis** - generate (instruction, output) pairs via seed expansion
- **Preference synthesis** - produce chosen/rejected pairs for DPO and RLHF
- **Distillation** - teacher model outputs become student training targets
- **Augmentation** - paraphrase, back-translate, or reformat existing examples
- **Grounded generation** - RAG over domain docs ensures factual responses
- **Negative mining** - generate hard negatives for contrastive training
- **Multi-lingual synthesis** - translate or generate in target languages
- **Provenance metadata** - record generator model, prompt, and pipeline version

