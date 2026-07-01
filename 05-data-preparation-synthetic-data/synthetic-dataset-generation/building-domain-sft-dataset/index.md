---
title: Building a Domain SFT Dataset
layout: default
---

# Building a Domain SFT Dataset

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **Building a Domain SFT Dataset**

---

## Overview

Building a domain-specific SFT dataset combines domain knowledge acquisition, example generation, and rigorous curation. Start by defining target capabilities and failure modes, then gather seed documents, FAQs, and expert-written examples from the domain.

Use RAG-grounded generation to produce factually anchored Q&A pairs from domain documents rather than relying on the LLM's parametric knowledge alone. Filter with domain-specific rubrics, deduplicate aggressively, and have domain experts review a statistically significant sample before training.

Iterate: fine-tune a baseline, evaluate on domain benchmarks, collect failure cases from evaluation, add them to the dataset, and retrain. This closed loop is how production domain models reach reliable performance.

## Key Concepts

- **Capability definition** - specify tasks, tone, and knowledge boundaries upfront
- **Seed corpus** - domain documents, manuals, FAQs, and expert-written examples
- **RAG-grounded generation** - generate Q&A pairs anchored to source documents
- **Expert review** - domain specialists validate factual accuracy and terminology
- **Evaluation-driven iteration** - add failure cases from eval runs to next dataset version
- **Format consistency** - single chat template and schema across all examples
- **Negative examples** - include common misconceptions and how to handle them
- **Version control** - tag dataset versions with eval scores for traceability

