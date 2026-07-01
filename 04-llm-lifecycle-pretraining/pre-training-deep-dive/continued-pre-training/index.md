---
title: Continued Pre-Training (CPT) for domain adaptation
layout: default
---

# Continued Pre-Training (CPT) for domain adaptation

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Pre-Training Deep Dive](/04-llm-lifecycle-pretraining/pre-training-deep-dive/) · **Continued Pre-Training (CPT) for domain adaptation**

---

## Overview

**Continued Pre-Training (CPT)** extends a base model's pre-training on domain-specific or task-relevant unlabeled text before supervised fine-tuning. Unlike SFT (which teaches instruction following on labeled pairs), CPT injects **domain knowledge** into the model's weights by continuing the CLM objective on specialized corpora-medical literature, legal documents, code repositories, or internal company data.

CPT is most valuable when the target domain is underrepresented in the base model's original training data. A general-purpose LLM may know little about your company's products, internal terminology, or specialized field. CPT on 1–10B tokens of domain text can significantly improve downstream task performance without the cost of full pre-training from scratch.

The key engineering decisions are: how much CPT data to use, what learning rate (typically 10× lower than pre-training), and when CPT helps vs when SFT alone is sufficient.

## Key Concepts

- **Domain knowledge injection** - CPT adds specialized vocabulary, facts, and patterns to model weights via CLM
- **Continues CLM objective** - Same next-token prediction as original pre-training, not instruction following
- **Typical data volume** - 1–10B tokens of domain text; far less than full pre-training (1T+ tokens)
- **Lower learning rate** - Use 1e-5 to 5e-5 (vs 3e-4 for pre-training) to avoid catastrophic forgetting
- **Before SFT** - CPT is applied to the base model before supervised fine-tuning on task-specific labeled data
- **Catastrophic forgetting risk** - Too much CPT or too high a learning rate degrades general capabilities
- **When to use CPT** - Domain is specialized (medical, legal, finance) or base model lacks relevant knowledge
- **Evaluation** - Measure domain perplexity and downstream task performance to determine CPT effectiveness

