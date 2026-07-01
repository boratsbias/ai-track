---
title: Domain-specific fine-tuning best practices
layout: default
---

# Domain-specific fine-tuning best practices

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Supervised Fine-Tuning (SFT)](/06-sft-peft-preference-alignment/supervised-fine-tuning/) · **Domain-specific fine-tuning best practices**

---

## Overview

Domain-specific fine-tuning adapts a general-purpose LLM to specialized fields such as medicine, law, finance, or code. It requires domain-curated datasets with accurate terminology, appropriate reasoning patterns, and task formats specific to the field.

Key considerations include: preventing catastrophic forgetting of general capabilities, ensuring factual accuracy through RAG-grounded training data, complying with domain regulations, and evaluating on domain-specific benchmarks rather than general-purpose leaderboards.

Domain fine-tuning often uses smaller learning rates, fewer epochs, and mixes general instruction data with domain data to maintain broad capabilities.

## Key Concepts

- **Domain corpus** - curated texts, Q&A, and task examples from target field
- **Terminology** - model learns domain-specific vocabulary and conventions
- **Factual grounding** - RAG-based generation ensures training data accuracy
- **Catastrophic forgetting** - mix 10–20% general data to retain broad capabilities
- **Regulatory compliance** - HIPAA, legal ethics, or financial regulations may apply
- **Domain benchmarks** - MedQA, LegalBench, FinQA for evaluation
- **Conservative training** - lower LR (1e-5 to 5e-5), 1–2 epochs to avoid overfitting
- **Expert validation** - domain specialists review outputs before deployment

